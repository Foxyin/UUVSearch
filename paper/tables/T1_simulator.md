# Table 1. Simulator and protocol parameters

All values are read from the configuration files named in the Source column. Rows marked "code constant" have no yaml key and cite the implementing code instead (the five-action set, the occlusion rule, and the observation dimension). Source files: `config/env/continuous_square.yaml`, `config/maps.yaml`, `docs/04-maps/maps_meta.json`.

| Section | Parameter | Value | Source key |
|---|---|---|---|
| Grid | Cell size | 30.0 m | config/env/continuous_square.yaml: map.resolution; config/maps.yaml: resolution |
| Grid | Domain side length | 420.0 m | config/env/continuous_square.yaml: map.length |
| Grid | Training map M1 extent | 14 x 14 cells | config/maps.yaml: maps.M1.size; docs/04-maps/maps_meta.json: M1.size |
| Grid | Evaluation map extents | M1-M3 14 x 14; M4 20 x 20; M5 16 x 16 | docs/04-maps/maps_meta.json: M{1..5}.size; config/maps.yaml: maps.M{1..5}.size |
| Time | Simulation time step | 30.0 s | config/env/continuous_square.yaml: auv.time_step |
| Time | Cruise speed | 1.0 m/s | config/env/continuous_square.yaml: auv.cruise_speed |
| Time | Displacement per step | 30.0 m = 1 cell | derived: auv.cruise_speed x auv.time_step; equals map.resolution |
| Action | Heading change set | {-90, -45, 0, +45, +90} deg | code constant: envs/continuous_env.py ACTION_ANGLES; bounded by config/env/continuous_square.yaml: auv.max_heading_change=90 |
| Action | Kinematic order | move with previous heading, then turn | code constant: envs/auv_model.py step(); one-step actuation lag |
| Sonar | Model | circle | config/env/continuous_square.yaml: sonar.type |
| Sonar | Maximum range | 3 cells (90.0 m) | config/env/continuous_square.yaml: sonar.max_range; config/maps.yaml: sonar_range |
| Sonar | Occlusion | line-of-sight; obstacles cast shadows | code constant: envs/sonar_model.py _is_visible (Bresenham); no yaml key |
| Detection | Deterministic mode | detect iff target cell in FOV | config/env/continuous_square.yaml: detection.mode=deterministic |
| Detection | Sampled-mode Pd curve | linear: Pdmax(1-0.45 d/R); steep: Pdmax(1-0.80 (d/R)^2) | config/env/continuous_square.yaml: detection.pd_curve, detection.pd_max |
| Detection | False-alarm rate | 0.00 | config/env/continuous_square.yaml: detection.pfa |
| Observation | Patch radius / channels | 5 cells / 4 channels | config/env/continuous_square.yaml: obs_patch_radius; obs.* (4 patches) |
| Observation | Observation dimension | 488 = 4 x (2 x 5 + 1)^2 + 4 | derived: 4 patches of (2*obs_patch_radius+1)^2 plus AUV pose (4); config/env/continuous_square.yaml: obs.mode=v1 |
| Observation | Channel semantics | coverage / uncertainty / probability / obstacle | config/env/continuous_square.yaml: obs.uncertainty, obs.obstacle, obs.probability |
| Observation | Global access | none (local patches only) | config/env/continuous_square.yaml: obs.mode=v1; frontier_v1 is inactive |
| Energy | Straight move | 1.0 | config/env/continuous_square.yaml: energy.straight |
| Energy | Turn cost | 0.5 per 45 deg | config/env/continuous_square.yaml: energy.turn_per_45 |
| Energy | Collision cost | 1.0 | config/env/continuous_square.yaml: energy.collision |
| Energy | Budget (protocol) | set per suite; env yaml leaves it null | config/env/continuous_square.yaml: energy.budget_mult (null); the active 2.5x multiplier is a Gate 1/2 suite setting, not an environment constant |

Note: the env yaml leaves `energy.budget_mult` null; the 2.5x budget used in Gate 1/2 is applied by the suite configs and is therefore not tabulated as an environment value here.
