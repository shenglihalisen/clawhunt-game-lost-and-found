# 玩法与工程设计草案

## 核心循环
`S01_RECEIVE（待登记）→ S02_SORT（分类）→ S03_MATCH（认领匹配）→ S04_SETTLE（结算/进入下一件）`

## 数据结构
- `ITEMS`：16 件虚构失物，字段 `name / cat / place / time / owner`；按固定种子洗牌生成每局 10 件队列。
- `queue[n]`：`{id, item, claims:[item, decoy], correctClaim}`；干扰项取自同类别其他失物，保证必须核对地点与时间线索。
- `state`：`seed, queue, pos, score, sat, selectedCat, phase, paused, particles, events`。
- 存档 schema（`localStorage['lost-and-found-station-v1']`）：`{seed:int, pos:int, score:int, sat:int}`。

## 评分与反馈
- 分类正确：进入认领阶段（+0 分），`events` 记 `S02_SORT ok`。
- 分类错误：满意度 -5，停留本阶段，提示期望类别线索。
- 认领正确：得分 `100 + max(0, 20 - pos % 20)`，推进一件，`events` 记 `S03_MATCH ok`。
- 认领错误：得分 -10（不低于 0），满意度 -5。

## 渲染与性能
- Canvas 2D 960×540，CSS 等比缩放；`requestAnimationFrame` 主循环；固定 16 件物品池、12 粒子上限，无外部资源请求。
- Web Audio `OscillatorNode` 合成提示音，首次用户手势后可用；不可用时静默降级。
