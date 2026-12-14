# 江苏电信 IPTV

数据源 https://chinaiptv.pages.dev/Multicast/jiangsu/telecom.txt

江苏电信IPTV.m3u 适合交给 rtp2httpd 作为上游，电视继续订阅 http://192.168.123.1:5140/playlist.m3u 。tv.m3u 已转换为 HTTP，可直接导入电视，两种方式任选其一。保留所有不同线路，按原顺序排列，电视版给同名备用线路加编号。未检测线路可用性。

## 订阅地址

- [原始组播版，供 rtp2httpd 读取](https://raw.githubusercontent.com/wwng2333/jsdx-iptv/main/江苏电信IPTV.m3u)
- [HTTP 版，供电视直接订阅](https://raw.githubusercontent.com/wwng2333/jsdx-iptv/main/tv.m3u)

## GitHub 自动更新

首次推送、修改脚本或工作流、每天北京时间 04:17 以及 Actions → Update IPTV → Run workflow 均可触发。需允许 Actions 写入 main。只有内容变化时才提交。在线获取不足 100 条或低于上次的 70% 时停止更新，检查上游后再调整阈值。

电视可直接订阅 https://raw.githubusercontent.com/wwng2333/jsdx-iptv/main/tv.m3u 。如电视访问 GitHub 不稳定，推荐让路由器读取原始组播版，电视使用局域网订阅地址。不要把 rtp2httpd 端口开放到公网。

在 Settings → Secrets and variables → Actions → Variables 添加 RTP_PROXY 可修改代理根地址，修改后手动运行一次。

## 本地运行

Python 3.9+，仅需标准库。运行 python convert.py 在线更新，或 python convert.py telecom.txt 离线转换。可追加 --proxy http://192.168.123.1:5140 。输出到当前目录。
