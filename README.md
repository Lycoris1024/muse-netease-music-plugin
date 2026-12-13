# Muse 网易云音乐插件 (muse-netease-music-plugin)

让 Muse 连接你的网易云音乐：搜歌推荐、歌单与听歌记录、收藏歌曲、一点直达 App 播放。

## 功能

- 扫码登录网易云音乐账号（cookie 只保存在本地 `cookie.txt`，不会上传）
- 搜歌、按你的听歌口味推荐歌曲
- 生成 `orpheus://` 跳转链接，一点直达网易云 App 自动播放
- 拉取歌单列表和「我喜欢的音乐」
- 拉取最近一周 / 全部时间的听歌排行
- 收藏歌曲到「我喜欢的音乐」（已实测可用，收藏后会验证歌曲确实进入列表）

## 使用

```bash
npm install
npm run login     # 生成二维码，用网易云 App 扫码确认
npm run analyze   # 拉取数据并生成报告
python3 src/like.py <歌曲ID>   # 收藏歌曲到「我喜欢的音乐」
```

登录状态一般可维持数周，过期后重新 `npm run login` 即可。

## 情绪分析（可选）

通过听歌记录观察自己最近的情绪状态：这周单曲循环什么、深夜听什么、歌单风格有没有变化。`npm run analyze` 会输出一份简单的情绪观察报告（高频歌曲、艺人分布、关键词情绪倾向）。

> 这是观察和陪伴，不是心理诊断。分析结果请结合自己的真实感受校对。

## 已知限制：无法远程播放

网易云音乐没有开放远程播放控制接口，本工具**无法从云端直接控制你手机上的播放**（无法远程开始播放、暂停或切歌）。推荐歌曲时只能生成跳转链接，由你点击后在网易云 App 内播放。这与 Spotify 等开放了远程控制接口的平台不同，属于平台限制，非本工具的缺陷。

## 自动跳转声明

本工具推荐歌曲时可能生成 `orpheus://song/<歌曲ID>/?autoplay=1` 形式的链接。点击该链接即表示你同意自动跳转到网易云音乐 App 并自动播放对应歌曲；如不同意，请勿点击此类链接，可改用普通网页链接 `https://music.163.com/song?id=<歌曲ID>` 手动打开。

## 隐私

- `cookie.txt` 相当于登录凭证，已加入 `.gitignore`，请勿分享给任何人
- 听歌数据只保存在本地，不会上传到任何服务器

## 致谢 / 原作者

本项目基于以下开源项目，在此感谢原作者：

- [Binaryify/NeteaseCloudMusicApi](https://github.com/Binaryify/NeteaseCloudMusicApi) — 网易云音乐 Node.js API 原作者
- [NeteaseCloudMusicApiEnhanced/api-enhanced](https://github.com/NeteaseCloudMusicApiEnhanced/api-enhanced) — 社区维护的增强版，npm 包 `@neteasecloudmusicapienhanced/api`

本仓库只包含调用上述 API 的客户端代码，不包含网易云音乐的任何官方接口实现。网易云音乐没有公开 API，本项目使用的是社区逆向的非官方接口，仅供个人学习使用，请勿用于商业用途，使用风险自负。

## License

MIT
