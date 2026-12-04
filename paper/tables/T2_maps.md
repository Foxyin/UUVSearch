# Table 2. Evaluation maps

Map statistics are read from `docs/04-maps/maps_meta.json` (written by `scripts/export_maps.py` from `config/maps.yaml`); held-out flags come from `config/maps.yaml`. Empirical obstacle ratio is computed as `obstacle_cells / size^2`; the design ratio is the generator parameter. `L_cov = free_cells/(2R) + 2*lanes`, R = sonar_range = 3.

| Map | Grid | Free cells | Obstacle cells | Obstacle ratio (empirical / design) | L_cov (cells) | Held-out | Generator | Seed | Connected | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 | 14 x 14 | 178 | 18 | 0.092 / 0.10 | 35.67 | no | random | 42 | yes | maps_meta.json: M1.{size,free_cells,obstacle_cells,lanes,L_cov,connected}; maps.yaml: maps.M1.{held_out,obstacle_ratio} |
| M2 | 14 x 14 | 169 | 27 | 0.138 / 0.15 | 34.17 | no | random | 42 | yes | maps_meta.json: M2.{size,free_cells,obstacle_cells,lanes,L_cov,connected}; maps.yaml: maps.M2.{held_out,obstacle_ratio} |
| M3 | 14 x 14 | 170 | 26 | 0.133 / n/a | 34.33 | no | structured | 42 | yes | maps_meta.json: M3.{size,free_cells,obstacle_cells,lanes,L_cov,connected}; maps.yaml: maps.M3.{held_out,obstacle_ratio} |
| M4 | 20 x 20 | 360 | 40 | 0.100 / 0.10 | 68.00 | yes | random | 42 | yes | maps_meta.json: M4.{size,free_cells,obstacle_cells,lanes,L_cov,connected}; maps.yaml: maps.M4.{held_out,obstacle_ratio} |
| M5 | 16 x 16 | 148 | 108 | 0.422 / n/a | 30.67 | yes | maze | 42 | yes | maps_meta.json: M5.{size,free_cells,obstacle_cells,lanes,L_cov,connected}; maps.yaml: maps.M5.{held_out,obstacle_ratio} |

Totals: free cells = 1025 across the five maps; obstacle cells = 219.

Note: M4 has `filled_isolated = 1` in `maps_meta.json` -- one unreachable free cell under seed 42 was converted to an obstacle before evaluation, so its obstacle count includes that filled cell (40 = 39 generated + 1 filled). M3 (structured) and M5 (maze) have no design obstacle ratio because their generators place walls by rule, not by a Bernoulli ratio; `maps.yaml` leaves the key absent (shown as n/a).
