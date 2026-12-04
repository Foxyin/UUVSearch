# 3 Method

## 3.1 Search task

The task is a single-vehicle search over a grid world with static obstacles and one static target. The obstacle map is unknown to the controller; the vehicle receives a local obstacle patch that is privileged relative to the sonar (Section 3.4, disclosed in Section 8). The vehicle, an autonomous underwater vehicle (AUV), carries a sonar with a circular field of view (FOV) of radius 3 cells and moves one cell per step. The target occupies one free cell, placed uniformly at random over all free cells including the border. An episode ends when the target is detected, when the energy budget is exhausted, or when a step cap is reached. We study the search-only problem: the vehicle does not confirm detections, re-acquire targets, or classify contacts. Formally, the environment is a partially observable decision process whose state contains the full obstacle map, the vehicle pose, and the target position. Actions, reward, and energy accounting are shared by all methods, scripted and learned, so differences reflect information use rather than different dynamics or budgets.

## 3.2 Sonar and detection

The sonar returns the free cells inside a circular FOV of radius 3 cells. A cell is visible only if the segment from the vehicle to that cell does not cross an obstacle, so obstacles cast occlusion shadows and the visible set is not a disc. Obstacle cells do not return echoes.

Two detection tiers exist. The deterministic tier, the default in all confirmatory comparisons, detects the target exactly when its cell is visible and produces no false alarms. The sampled tier draws a Bernoulli outcome for each examined cell. A target cell is detected with probability of detection Pd(d) at range d, and a free non-target cell produces a false alarm with probability of false alarm Pfa. The main curve is Pd(d) = pd_max (1 - 0.45 d/R), with pd_max in {0.9, 0.7, 0.5} and Pfa in {0, 0.02, 0.05}. A steeper curve, pd_max (1 - 0.80 (d/R)^2), and clustered false alarms are defined but not used in this study. A target-cell echo ends the episode; a false-alarm contact is logged but does not.

Four assumptions are explicit. Echoes are independent across steps, so repeated dwell does not accumulate detection probability. There is no classification error: target echoes are detections and false alarms fall on non-target cells. False alarms neither create targets nor alter the map beyond the belief update. Detection probability depends on range only, not on bearing or bottom type.

## 3.3 Belief map

The vehicle maintains a target-presence probability over free cells in odds form. Let o(c) denote the odds for cell c. Inside the FOV, an echo multiplies the odds by Pd/Pfa and the absence of an echo multiplies them by (1 - Pd)/(1 - Pfa). Cells outside the FOV and obstacle cells are not updated; obstacle cells keep posterior probability zero and are excluded from normalization. When Pfa = 0, an echo assigns probability one to the examined cell and the absence of an echo multiplies the odds by (1 - Pd). The posterior is normalized once over the free-cell mask. Under deterministic detection the update is exact: examined free cells are set to zero, unexamined free cells remain uniform, and the posterior therefore equals one minus coverage on the free-cell mask. This identity underpins the observation variants below.

## 3.4 Observation, action, and collision

The observation consists of four 11 by 11 patches (coverage, uncertainty, probability, and obstacle occupancy) plus four state scalars, for 488 dimensions. The uncertainty channel is configured with a decay of one and is therefore identical to one minus coverage; the 121 redundant dimensions keep the interface fixed. Under deterministic detection with no false alarms, the probability patch is collinear with the uncertainty patch. The coverage-only variant, used in conditions C0c and C3c (Section 4.4), sets the probability patch to zero and leaves the other channels and the dimension unchanged, so the two variants differ only in the belief channel; with Pfa > 0, the posterior is no longer a function of coverage alone. The obstacle patch has a radius of five cells, larger than the sonar range of three: a privileged short-range obstacle channel, disclosed in Section 8.

The state scalars are normalized position and the sine and cosine of heading. The five actions are heading changes of -90, -45, 0, +45, and +90 degrees. The vehicle moves one cell per step and turns after translating, so a commanded turn is realized with a one-step lag. There is no speed control and forward speed is nonzero, so the vehicle cannot stop to inspect a region. Collisions return the vehicle to its previous cell, rotate it randomly by 90 to 180 degrees in either direction, and cost energy. The random rotation is a stochastic source for every method, and collisions can chain when the vehicle is trapped between obstacles.

## 3.5 Energy accounting

Energy is measured in equivalent cells: 1.0 for translation, 0.5 per 45 degrees of absolute turning, and 1.0 for a collision. The budget is E_max = m times the free-cell count, with m in {1.5, 2.5, 4.0} for tight, medium, and loose settings, and it is identical for all methods. The budget scales with map size and obstacle density rather than being a fixed step count. A hard cap of twice the budget in steps also applies, so episodes stay finite even when energy is wasted on turning or collisions. Either limit produces a right-censored time to find (TTF). Energy constrains the episode but is not part of the reward. The reward is inherited unchanged and no shaping is added, which keeps it identical across conditions and avoids confounding a change in detection or budget with a change in the optimization target.

---

**Claim check (Section 3)**

1. Supports C0: Sections 3.1-3.5 fix the simulator, information model, and budget conventions that all comparisons share.
2. Supports C1 only definitionally: the observation, action set, and budget defined here are the inputs to the M1 comparison; this section contains no performance evidence.
3. Supports C2 only definitionally: the deterministic and sampled detection tiers implemented here are the conditions varied in the cross-map and degradation analyses.
4. Supports C3a: the censoring convention (budget or step cap produces a right-censored TTF) determines why energy exhaustion is a numerator convention rather than a finding.
5. Unsupported here: the mechanism claim in C3b (strip lock-in) is not supported by this section; the sentences about the reward being unchanged and about the privileged obstacle channel are design disclosures, not evidence.

## Change log (round 2)

- Section 3.1: replaced the claim that the obstacle map is "learned only from sonar returns and collisions" with the actual interface: a local obstacle patch privileged relative to the sonar (decisions 36.2-1).
- Section 3.2: relabelled the steep detection curve and clustered false alarms as "defined but not used in this study" (decisions 36.2-2).
- Section 3.4: removed the claim of a sonar-limited obstacle-patch variant in the appendix (decisions 36.2-3).
