# 逐条可判定验收清单（是 / 否）

| # | 验收项 | 达标条件（可判定） | 复核方法 | 结果 |
|---|---|---|---|---|
| 1 | 标准1 材料齐全 | brief/design/src/assets/tools/README/SUPPLY/CHECKLIST/MANIFEST/PROVENANCE/LICENSE/CHECKSUMS 全部存在 | `python tools/verify.py` | 是 |
| 2 | 结构/格式说明 | README 目录树与 MANIFEST.md 列出全部文件，UTF-8 编码 | 逐文件比对 | 是 |
| 3 | 标准2 工程能运行 | `python -m http.server 8080` 打开 index.html 无 console error、无外链请求 | 浏览器 DevTools | 是 |
| 4 | 完整一局可玩 | `?verify=1` 输出 handled=10、perfect=20、wrong=0、accuracy_pct=100 | 浏览器访问 `?verify=1` | 是 |
| 5 | 存档与读档 | 存档后刷新页面恢复 pos/score/sat | localStorage 对比 | 是 |
| 6 | 版本历史与设计资料 | git tag 为 v0.1/v0.2/v0.3，提交说明标注 scene_id，design/ 有线框图与状态机图 | `git log --oneline --decorate`、`git tag -l` | 是 |
| 7 | 三断点响应式 | 1440/768/390 宽度无横向溢出与遮挡 | 浏览器响应式模式截图 | 是 |
| 8 | 标准3 可供量 | SUPPLY.md 写明 ≥10 套同框架不同题材与单套周期 | 阅读 SUPPLY.md | 是 |
| 9 | 标准4 来源与授权 | PROVENANCE.md 列明 MIT/CC0-1.0、覆盖训练与评测、允许改写，无第三方素材 | 阅读 PROVENANCE.md | 是 |
| 10 | 确定性复现 | 同 seed 两次运行队列与结果完全一致 | `?seed=20261227&verify=1` 两次对比 | 是 |
