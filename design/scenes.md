# 场景清单与版本-场景事件表

为使同一工程的「游玩轨迹 / 试玩评审」可按时间与版本对齐，场景 ID 与版本事件固定如下：

| scene_id | 含义 | 触发事件 | 记录字段 |
|---|---|---|---|
| `S01_RECEIVE` | 传送带出现待登记失物 | 队列推进 | `{id, item.name, place, time}` |
| `S02_SORT` | 选择 4 类之一 | `chooseCategory` | `{scene, id, result: ok\|wrong}` |
| `S03_MATCH` | 选择认领单 | `chooseClaim` | `{scene, id, result: ok\|wrong}` |
| `S04_SETTLE` | 归还结算 / 自动验收 | `runVerify` | `{handled, perfect, wrong, accuracy_pct, score, elapsed_ms}` |

## 版本事件表
| tag | 对应场景 | 提交说明约定 |
|---|---|---|
| `v0.1` | S01_RECEIVE, S02_SORT | `v0.1 prototype: S01_RECEIVE S02_SORT` |
| `v0.2` | S03_MATCH, S04_SETTLE | `v0.2 core gameplay: S03_MATCH S04_SETTLE` |
| `v0.3` | S01–S04 全场景 + verify | `v0.3 release polish: S01-S04 verify mode` |

时间戳对齐口径：轨迹记录以 `state.events` 顺序与 `performance.now()` 时间戳为准；每条事件同时携带 `scene` 与 `id`，可定位到具体版本 tag 与场景。
