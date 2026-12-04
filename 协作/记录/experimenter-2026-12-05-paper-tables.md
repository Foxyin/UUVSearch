# experimenter 记录 — 2026-12-05 — 论文 Table 1/2（T1/T2）

## 1. 任务与对象

- 任务：为论文补 Table 1（仿真参数）与 Table 2（五图统计），由脚本从只读配置生成；表内每个数值标注来源键。
- 分支：`feat/gate1-protocol`，开工 HEAD `c2be26a`；结束时同分支，未合 main。
- 只读数据源：`config/env/continuous_square.yaml`、`config/maps.yaml`、`docs/04-maps/maps_meta.json`（`docs/04-maps/M1..M5.json` 为同源单图副本）。
- 未触碰：`results/`、`docs/`、`paper/draft/`、任何 `gate2_*`/`gate2b_*`/`gate3_*` 文件。

## 2. 做了什么

1. feat 分支原本没有 `scripts/paper_tables.py`（main 上是 T3/T4 版，152 行）。用 `git show main:scripts/paper_tables.py` 取到该版本，新建 `scripts/paper_tables.py`（feat 版 = main 的 T3/T4 生成逻辑 + 新增 T1/T2），这样将来 feat→main 合并时文件是 main 版的超集、不会丢 T3/T4。
2. 新增 `--tables`（逗号分隔，`T1,T2,T3,T4`，默认 `T3,T4` 保持 main 行为）：
   - `--tables T1,T2` → 只读 yaml/json，产出 `paper/tables/T1_simulator.md`、`paper/tables/T2_maps.md`；
   - `--tables T3,T4` → 仍走原 `--summary` + `assert_summary()` 逻辑，行为不变。
3. `build_t1()`：24 行 × 4 列（Section / Parameter / Value / Source key），覆盖网格、分辨率、时间步长、动作集、声呐型号/量程/遮挡、检测档、488 维观测、能量口径；脚本内对 `length/resolution == M1.size`、`4*(2*5+1)^2+4 == 488` 做断言。
4. `build_t2()`：5 行 × 11 列（Map / Grid / Free / Obstacle / 经验与设计障碍率 / L_cov / Held-out / Generator / Seed / Connected / Source）；脚本内对 `free+obstacle == size^2`、`L_cov == free/(2R)+2*lanes`、`held_out` 两源一致做断言，并给出总 free=1025、obstacle=219。
5. 生成并核验两张表；`python -m py_compile` 通过；`tests/run_tests.py` 11/11。

## 3. 证据

命令（仓库根，`D:\Anaconda\envs\UUVSearch\python.exe`）：

```
python scripts/paper_tables.py --tables T1,T2
python -m py_compile scripts/paper_tables.py
python tests/run_tests.py
```

产物：

- `paper/tables/T1_simulator.md`（31 行；24 条参数行，每行末列写明 yaml key / json 字段）
- `paper/tables/T2_maps.md`（15 行；5 图 + 总计 + 两条脚注）

T2 关键值（全部来自 `maps_meta.json`）：

| Map | Grid | free | obstacle | L_cov | held-out |
|---|---|---|---|---|---|
| M1 | 14×14 | 178 | 18 | 35.67 | no |
| M2 | 14×14 | 169 | 27 | 34.17 | no |
| M3 | 14×14 | 170 | 26 | 34.33 | no |
| M4 | 20×20 | 360 | 40 | 68.00 | yes |
| M5 | 16×16 | 148 | 108 | 30.67 | yes |

## 4. 结论

- T1/T2 全部数值可回溯到 `config/env/continuous_square.yaml`、`config/maps.yaml`、`docs/04-maps/maps_meta.json` 的具名键；脚本不接收手填数字参数。
- 三条协议常量在任何 yaml/json 中都没有键：五档动作集、声呐遮挡规则、488 维观测。表中这三行显式标为 `code constant` 并引用 `envs/continuous_env.py ACTION_ANGLES`、`envs/sonar_model.py _is_visible`、`envs/auv_model.py step()`，不伪装成配置键；488 维由 `obs_patch_radius` 推导并在脚本里断言。
- 能量预算（2.5×）属于 suite 协议层、不在 env yaml；表中只写“env yaml 为 null”，不把 2.5 作为环境常数抄进表，避免无来源数字。

## 5. 卡点

1. `maps_meta.json` 的 `L_cov` 只保留 4 位小数（如 35.6667），严格等值断言会因 3.3e-5 的舍入差失败；脚本断言容差改为 5e-4。
2. M3（structured）/M5（maze）在 `config/maps.yaml` 中没有 `obstacle_ratio` 键（生成器按规则放墙），T2 的设计障碍率显示 `n/a` 并加脚注，未反推。
3. M4 的 `obstacle_cells=40` 含 1 个被填充的不可达自由格（`filled_isolated=1`），T2 已用脚注说明 40 = 39 + 1。
4. main 与 feat 的 `scripts/paper_tables.py` 内容分叉：main 只有 T3/T4，feat 现在有 T1–T4。合并 feat→main 时以 feat 版为准即可（是 main 的超集），但需要 owner 确认不覆盖 main 上后续对 T3/T4 的改动。

## 6. 机制反馈

- “数据源只读 config/env/*.yaml、config/maps.yaml、docs/04-maps/*.json”与 T1 要填的“动作集/遮挡/488 维”不完全对齐：这三项只存在于代码。本轮按“显式披露 + 引用代码”处理，建议把这类行的规则写进 brief 模板，避免下一轮各人处理方式不同。
- 表格生成器同时承担 T1/T2（配置）与 T3/T4（结果）两类数据源，建议论文仓库固定“一个 paper_tables.py + --tables 子集”的入口，避免再出现两个分支各一份实现。

## 7. 下一步

- 无阻塞项。等 owner 决定是否把 feat 版 `paper_tables.py` 同步回 main（保留 T3/T4），以及 T1/T2 的列宽/字段是否要按期刊模板再裁剪。
- 若后续要生成 T3/T4，本脚本的 `--tables T3,T4` 未改行为，可直接复用。
