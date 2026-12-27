# 自审与质量审查报告（失物招领站 · 可运行游戏工程）

- 审查对象：本仓库 v0.3（`src/`、`design/`、`tools/verify.py`、文档与校验清单）
- 审查方法：① `python tools/verify.py` 静态与校验和检查；② Node.js 执行 `src/game.js` 的 `?verify=1` 与错误分支回放；③ 逐行代码走读；④ 对照 `brief.md` R1–R12 与 `CHECKLIST.md` 逐条核对。
- 审查结论：修复 1 项高优先级问题后，全部自动检查通过；无未关闭的高/中优先级缺陷。

## 一、发现与处理

| 编号 | 级别 | 发现 | 处理 | 状态 |
|---|---|---|---|---|
| R-01 | 高 | `src/game.js` 为轨迹回放导出 `chooseCategory/chooseClaim` 后未重建 `CHECKSUMS.sha256`，`tools/verify.py` 报 `checksum mismatch: src\\game.js` | 重新生成 `MANIFEST.md` 与 `CHECKSUMS.sha256`，复测 `passed=true`、`errors=[]` | 已修复 |
| R-02 | 中 | 内置 `?verify=1` 只走全对路径，未验证错误分类/错误认领的扣分与停留逻辑 | 用 `chooseCategory` 注入错误类别回放：错误分支满意度 -5、不推进、提示正确类别；整局 10 件含 2 次错误后 `final_sat=90`、`wrong_actions=2`（见 play-trajectory 包证据） | 已验证 |
| R-03 | 低 | Web Audio 在首次用户手势前处于 suspended，自动验收时无声音 | 属浏览器策略，`beep()` 已 try/catch 静默降级，不影响 console 与验收 | 已记录 |
| R-04 | 低 | 自动验收用 Node + Canvas 2D stub 验证逻辑与数据，未做真实浏览器像素级 E2E | `CHECKLIST.md` 中三断点截图项标注为需在浏览器人工复核；逻辑层已由 `?verify=1` 与回放覆盖 | 已知边界 |

## 二、安全与合规走读
- 零 `fetch/XHR/WebSocket`、零外链资源；`tools/verify.py` 正则扫描 `src/` 无 `http(s)://`。
- 无 `eval`、`new Function`、动态脚本注入；`innerHTML` 仅拼接 `ITEMS` 常量与固定标签（非用户输入）。
- `localStorage` 仅保存 `{seed,pos,score,sat}` 四个数值字段，读取时做类型与范围校验。
- 全部姓名、地点、物品为虚构合成数据；无真实个人信息、凭证或第三方受限素材。

## 三、验收映射复核
`brief.md` R1–R12 每条在 `src/game.js` 中有对应实现，启动与复核命令见根目录 `README.md`；`CHECKLIST.md` 10 项均为可判定条件；`verification-evidence.json` 为本次实测输出（handled=10、perfect=20、wrong=0、accuracy_pct=100、score=1155）。

## 四、残余风险
- 音效质量与真实浏览器渲染效果属主观/环境相关项，不在自动断言范围。
- 如需扩展到原生 App 或多人联机，不在本包范围。
