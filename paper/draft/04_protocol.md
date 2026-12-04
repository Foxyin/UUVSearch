# 4 Protocol

The protocol fixes maps, controllers, evaluation, and decision rules; it is the object of claim C0. Simulator parameters are in Table 1, map statistics in Table 2, and the criteria ledger in Appendix Table A2. All methods share episodes and budgets.

## 4.1 Maps

Five maps are used. M1, a small random-obstacle grid, is the only training map. M2 raises obstacle density at the training scale, M3 replaces random obstacles with pipe corridors and clustered reef bands at the same scale, M4 is a larger random grid, and M5 is a corridor maze. M2 to M5 are absent from confirmatory training. M2 and M3 test layout and density shifts at the training scale; M4 and M5 test scale and structure. Border cells are free, and both target and vehicle may use them. Maps are generated once from fixed seeds, so every method faces identical geometry (Fig. 2; free-cell counts and coverage lower bounds in Table 2).

## 4.2 Controllers and information access

Seven scripted controllers and two learned agents are compared, grouped by the state they read. The same-information tier contains a random-heading lower bound and a probability-greedy controller that reads the local probability patch and a local ground-truth traversability mask. The global-belief tier contains an entropy-reduction controller over the five actions and a Bayesian myopic controller that drives to the highest-posterior free cell with A*; both read the global posterior. The global-coverage-memory tier contains an online lawnmower that follows boustrophedon transects, replans with A* around new obstacles, and accumulates a coverage map within the episode. The oracle tier contains a lawnmower variant with swath twice the sonar range, A* lane transitions, and look-ahead pure pursuit, and a greedy controller that drives to the nearest uncovered free cell; both use the full map and are full-information references, not fair opponents.

The learned agents are a deep Q-network (DQN) and soft actor-critic (SAC), trained for 200,000 steps on M1 with five seeds per condition, all reported. They receive the 488-dimensional observation, choose among the five headings, and are evaluated deterministically; the final checkpoint is primary and the training-selected best is in the appendix. A known-target shortest-path controller supplies a TTF lower bound, and a blind lane follower without coverage feedback supplies the independent reference for Gate 1; neither is ranked.

No scripted controller matches the learned observation exactly: the random controller sees nothing, the probability-greedy controller uses a privileged local mask, and the other controllers read state the agents cannot see. Equal-information claims are therefore restricted to the same-information tier, and comparisons with the full-information greedy controller use an oracle reference.

## 4.3 Common random numbers and paired evaluation

Episodes are indexed by map and evaluation seed. Within a seed all methods share the obstacle realization, start, target, and sonar-outcome stream, so comparisons are paired. Gate 2 evaluates every method on 300 seeds per map (seeds 1000 to 1299) and all five maps, for 1,500 episodes per run.

The primary metric is TTF in steps. Episodes that exhaust the budget or hit the step cap are right-censored. We report the Kaplan-Meier median TTF, the censoring rate, and a log-rank test. Conditional mean TTF over successful episodes is reported only with its sample size, because discarding censored episodes biases it toward short episodes. Secondary metrics are success rate, path length, energy, coverage at detection, and wasted steps.

Paired differences are computed on common (map, seed) pairs and stratified by training seed. We report the median difference, a bootstrap 95 percent interval with 1,000 resamples, a sign test, and a Wilcoxon signed-rank test. A difference is called faster or slower only when it reaches the larger of 20 percent of the reference median TTF and the per-map minimum detectable effect (MDE) and its interval excludes zero; otherwise the methods are indistinguishable. MDEs were computed before Gate 2 from Gate-1 paired TTF variance at 80 percent power and two-sided alpha 0.05: 5.2, 5.06, 4.8, 9.57, and 8.61 steps at 300 seeds per map, against 20 percent margins of 7.0, 7.6, 7.4, 14.8, and 9.3 steps from the full-information lawnmower median, so the margin binds on every map. P1 to P5 are Holm-corrected; P6 is exploratory.

## 4.4 Conditions and confirmatory comparisons

Gate 2 contains seven conditions. C0 uses deterministic detection, the medium budget, and the belief observation; C0c is C0 with the coverage-only observation. C1 to C3 set pd_max to 0.9, 0.7, and 0.5; C1 and C2 have no false alarms, and C3 adds a uniform false-alarm probability of 0.02. C3c is C3 with the coverage-only observation. C4 uses pd_max 0.7 without false alarms at the tight and loose budgets. With two algorithms and five training seeds, the six single-budget conditions contribute ten runs each and C4 contributes twenty, giving 80 runs of 1,500 evaluation episodes each.

Six comparisons were prespecified. P1 and P2 compare DQN and SAC with the full-information greedy controller under C0; P3 compares the C0-to-C3 change of the learned agent with that of the greedy controller; P4 compares C3 with C3c for DQN; P5 compares each method's tight-budget result with its medium-budget result; P6 compares SAC with DQN under C3 and is exploratory. P5 contrasts C4_1.5 with C0 and therefore varies detection and budget jointly; it is reported as a descriptive contrast, not as a causal budget effect. Training-progress diagnostics, a multi-map training variant, and a frontier-potential variant are reported separately and are not part of the confirmatory family.

## 4.5 Gates and preregistration

Gate 1 validates the measurement protocol without training. It evaluates the seven scripted controllers on all five maps with 100 seeds per map (3,500 episodes), plus a coverage arm with the two full-information controllers and the blind reference (1,500 episodes). Four criteria are checked on all five maps: MDE at 300 seeds below 20 percent of the reference median; full coverage in every episode of both coverage controllers; greedy no slower than the oracle controller in path@95 percent; and the blind reference no faster than the faster of the two. All four are met on all five maps.

Gate 1 is post-hoc protocol validation: its final criteria were frozen after the validation data had been collected, following ten documented revisions, eight of which changed a criterion, so no claim of a pre-registered pass is made. The criteria are invariant to a uniform multiplicative slowdown of every controller, so they certify that the measurement can resolve differences and that the controllers are mutually consistent, not that the coverage baselines are near-optimal. Absolute efficiency relative to the computed lower bounds is reported without judgment. Two deviations are disclosed: the two full-information controllers differ by at most 14.18 percent in path@95 percent on M1, and the blind reference is 9.09 to 32.37 percent slower than the faster of the two (Appendix Table A2).

Gate 2 follows a dated analysis plan frozen before training, fixing the matrix, comparisons, estimator, effect rule, and MDEs; no threshold was changed after data collection. Gate 3 examines the boundary of the Gate 2 result on final checkpoints without new training: effect sizes against the frozen margins, a four-category failure taxonomy (budget exhausted, step cap reached, slow success, other), and case trajectories stratified by normalized wasted steps. It is descriptive and adds no confirmatory tests.

---

**Claim check (Section 4)**

1. Supports C0: Sections 4.1-4.5 specify the benchmark and the decision rules that the protocol claim rests on, including the gates and the criteria ledger.
2. Supports C1 only operationally: it defines the M1 comparison, the pairing, and the effect rule that C1 uses; this section reports no outcome.
3. Supports C2 only operationally: it defines the five maps, the out-of-distribution split, and the frozen margins used to interpret cross-map differences.
4. Supports C3a and C3b operationally: it defines censoring, the failure taxonomy, and the boundary analysis that the observational claim depends on.
5. Unsupported here: no sentence in this section shows that the learned agents are slower or explains why; the Gate-1 validation supports protocol resolvability and controller consistency only, not baseline near-optimality.

## Change log (round 2)

- Section 4.2: corrected the online lawnmower's memory claim: its coverage map accumulates within the episode (the map is reset between episodes), not across episodes (decisions 36.2-4).
- Section 4.4: added the P5 joint-variation disclosure: C4_1.5 differs from C0 in both detection tier and budget, so P5 is descriptive and not a causal budget effect (decisions 36.2-5).
- Section 4.5: aligned the revision count with the ten-documented-revision statement in Section 8.1: ten documented revisions, eight of which changed a criterion (decisions 37.4 / owner request, this round).
