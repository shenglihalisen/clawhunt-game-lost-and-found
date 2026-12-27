# 失物招领站 · 可运行游戏工程

原创 HTML5 单机经营小游戏，纯静态、零外部依赖，面向「商业化上线项目·可运行游戏工程」评测素材交付。

## 目录结构与格式
```
game-engine-lost-and-found/  (本目录)
├── brief.md                 原始需求（R1–R12、三轮演进、合规边界）
├── design/                  设计草案、场景清单、线框图与状态机图（UTF-8 SVG/Markdown）
├── src/                     可运行参考成品：index.html / style.css / game.js
├── assets/                  自绘 SVG 图标（CC0-1.0）
├── tools/                   独立复核脚本 verify.py（仅 Python 标准库）
├── README.md                本说明
├── SUPPLY.md                同类可供量说明
├── CHECKLIST.md             逐条验收清单（是/否）
├── MANIFEST.md              文件清单、格式与编码
├── PROVENANCE.md            来源与授权说明
├── CHECKSUMS.sha256         SHA-256 校验清单
├── LICENSE                  MIT + CC0-1.0
└── .git/                    版本历史（tag: v0.1 / v0.2 / v0.3）
```
全部文本文件 UTF-8，换行 LF；代码无 BOM；无二进制依赖。

## 启动与操作
```sh
cd src
python -m http.server 8080
# 浏览器打开 http://127.0.0.1:8080/
```
- 快捷键 `1`–`4`：选择分类；点击认领单完成归还；`Space`：暂停/继续；`R`：重开；按钮「存档」写入 localStorage。
- 可选 URL 参数：`?seed=20261227` 指定确定性种子；`?verify=1` 自动完成一整局并在页面输出验收 JSON。

## 存档 schema
`localStorage['lost-and-found-station-v1'] = {"seed":int, "pos":int, "score":int, "sat":int}`

## 复核命令
```sh
python tools/verify.py
git log --oneline --decorate
git tag -l
```
浏览器复核：打开 `?verify=1`，核对 `#verify-result` 输出 `handled=10, perfect=20, wrong=0, accuracy_pct=100`，DevTools Console 无 error、Network 无外链请求；刷新后存档保持。
