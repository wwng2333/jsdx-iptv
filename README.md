# 江苏电信 IPTV

[原始组播 M3U 订阅](https://raw.githubusercontent.com/wwng2333/jsdx-iptv/main/江苏电信IPTV.m3u) · [更新记录](https://github.com/wwng2333/jsdx-iptv/actions)

把上面的链接填到 rtp2httpd 的外部 M3U 地址，电视继续使用路由器的 /playlist.m3u。保留同名频道的不同线路，未测试可播放性。

每天北京时间 04:17 或手动运行 Update IPTV。优先下载 [ChinaIPTV](https://chinaiptv.pages.dev/Multicast/jiangsu/telecom.txt)，失败时读取 [GitHub 备源](https://github.com/xisohi/CHINA-IPTV/blob/main/Multicast/jiangsu/telecom.txt)。在线数据少于 100 条或低于上次的 70% 时拒绝覆盖。仅有变化时提交组播列表。

Python 3.9+ 本地执行 python convert.py，也可附加本地 TXT 路径。加 --proxy http://router.lan:5140 可额外生成本地 tv.m3u，请替换为自己的路由器地址。
