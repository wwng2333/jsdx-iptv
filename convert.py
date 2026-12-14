"""江苏电信 TXT 转 M3U，Python 3.9+。"""
import argparse
import ipaddress
import http.client
import re
import urllib.request
from pathlib import Path
from collections import Counter

SOURCE = 'https://chinaiptv.pages.dev/Multicast/jiangsu/telecom.txt'


def parse(data):
    group = '未分组'
    seen = set()
    for i, line in enumerate(data.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        name, _, addr = line.rpartition(',')
        name, addr = name.strip(), addr.strip()
        if not name:
            raise ValueError(f'第 {i} 行缺少名称')
        if addr == '#genre#':
            group = name.replace('"', '”')
            continue
        match = re.fullmatch(r'(rtp|udp)://@?([0-9.]+):([0-9]{1,5})', addr)
        if not match:
            raise ValueError(f'第 {i} 行地址格式异常')
        proto, host, port = match.groups()
        if not ipaddress.IPv4Address(host).is_multicast or not 1 <= int(port) <= 65535:
            raise ValueError(f'第 {i} 行组播地址或端口无效')
        key = (name, proto, f'{host}:{port}')
        if key not in seen:
            seen.add(key)
            yield group, *key


def render(rows, proxy=None):
    lines = ['#EXTM3U']
    count = Counter()
    for group, name, proto, endpoint in rows:
        if proxy:
            count[name] += 1
            suffix = f' ({count[name]})' if count[name] > 1 else ''
            lines.extend([f'#EXTINF:-1 group-title="{group}",{name}{suffix}',
                          f'{proxy}/{proto}/{endpoint}', ''])
        else:
            lines.extend([f'#EXTINF:-1, {name}', f'{proto}://{endpoint}', ''])
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', nargs='?', type=Path, help='本地 TXT，省略时在线获取')
    parser.add_argument('--proxy', default='')
    args = parser.parse_args()
    proxy = args.proxy.rstrip('/')
    if proxy and not re.fullmatch(r'https?://[a-zA-Z0-9.-]+(?::[0-9]{1,5})?', proxy):
        parser.error('代理地址应为 http://主机:端口')
    if args.file:
        data = args.file.read_bytes()
    else:
        backup = 'https://raw.githubusercontent.com/xisohi/CHINA-IPTV/main/Multicast/jiangsu/telecom.txt'
        for url in (SOURCE, backup):
            try:
                with urllib.request.urlopen(url, timeout=30) as response:
                    data = response.read()
                if b'#genre#' not in data:
                    raise ValueError('未找到分组')
                print('下载成功', url)
                break
            except (OSError, http.client.HTTPException, ValueError) as exc:
                print('下载失败', url, exc)
        else:
            raise SystemExit('两个来源均失败，保留原文件')
    rows = list(parse(data.decode('utf-8-sig')))
    out = Path('江苏电信IPTV.m3u')
    previous = out.read_text(encoding='utf-8').count('#EXTINF:') if out.exists() else 0
    if not rows or (not args.file and len(rows) < max(100, previous * 0.7)):
        raise SystemExit('源列表为空或线路数异常下降，保留原文件')
    outputs = [(out, render(rows))]
    if proxy:
        outputs.append((Path('tv.m3u'), render(rows, proxy)))
    for path, content in outputs:
        tmp = path.with_suffix('.tmp')
        tmp.write_bytes(content.encode('utf-8'))
        tmp.replace(path)
    print(f'{len(set(r[1] for r in rows))} 个频道名，{len(rows)} 条线路')


if __name__ == '__main__':
    main()
