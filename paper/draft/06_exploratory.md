# 6 Exploratory studies

Gate 2 and Gate 3 leave two alternative explanations for the held-out gap that the confirmatory family cannot test: that the learned agents are simply under-trained at 200,000 steps, and that training on a single map cannot produce a policy that transfers to new geometry. This section addresses both with two exploratory blocks. Neither block is confirmatory: there is no pre-specified threshold, no multiplicity correction, and neither enters the P1-P6 comparisons. We report the estimates and state what they do not establish.

## 6.1 Training progress (E1)

E1 evaluates DQN and SAC checkpoints at four training steps, 20,000, 60,000, 100,000, and 200,000, on M1 and M4, with 300 evaluation episodes per checkpoint (Fig. A2). The checkpoints come from training seed 0; because a single training run underlies them, their medians are not directly comparable to the five-seed pooled medians in the main tables. Only these four checkpoints were evaluated. The intermediate checkpoints at 40,000 through 180,000, and maps M2, M3, and M5, were not evaluated, so the curves are a sparse sample of training progress rather than a full trajectory.

On M1 the KM median time to find falls from 35.0 to 28.0 steps for DQN and from 55.0 to 25.0 steps for SAC between 20,000 and 200,000 (Fig. A2). On M4, DQN moves from 120.0 to 108.0, then to 133.0, and finally to 95.0 steps; the curve is non-monotonic, with the 100k checkpoint worse than both its predecessor and its successor (Fig. A2). SAC on M4 falls from 163.0 to 145.0, 101.0, and 87.0 steps (Fig. A2). Censoring on M4 is also non-monotonic for DQN, moving through 26.3, 27.7, 38.7, and 20.0 percent across the four checkpoints (Fig. A2).

The final checkpoint is the best measured median for SAC on both maps and for DQN on M1. For DQN on M4 it is also the best measured value, but only because the curve is non-monotonic. At 200,000 the curves are still decreasing on M1 and for SAC on M4; we see no plateau at the last checkpoint. This is consistent with training still contributing at 200,000, but it does not show that 200,000 is sufficient, because only four checkpoints were measured and the intermediate range is missing. We therefore do not use E1 to claim that the learned agents' held-out gap is caused by the training budget.

## 6.2 Multi-map training (E2)

E2 trains the same agents on a rotating set of M1-M3 for 200,000 steps and evaluates them on all five maps. The block contains ten runs: two algorithms times five training seeds. Evaluation uses 300 seeds per map, and the comparison with C0 is paired on (training seed, map, evaluation seed). The paired median differences, E2 minus C0 with negative values meaning E2 is faster, are 0.0, 0.0, -2.0, -1.0, and 0.0 steps for DQN on M1 to M5, and 0.0, 0.0, 0.0, 0.0, and -7.0 steps for SAC.

The estimand must be stated because it changes the apparent result. The paired estimator above is the pre-registered one. If one first averages the per-seed medians and then differences, DQN on M3 yields -28.2 steps, a different quantity that describes between-seed variation rather than a paired change. The two estimates must not be mixed, and only the paired one is reported here.

Under the paired estimator, the changes are at most one to two steps on M1 to M4 and seven steps on M5 for SAC. The held-out M4 difference shrinks by at most one step, far short of closing the gap. In this design, multi-map training does not remove the out-of-distribution gap on M4. The M5 SAC value is a single-map point estimate under high censoring and does not reverse the M4 result. We do not read E2 as evidence that map diversity solves the generalization problem, nor as evidence that it cannot; with ten exploratory runs and no threshold, the block only bounds what this amount of map diversity changes.

---

**Claim check (Section 6)**

1. Supports the bound on the training-budget explanation: on M1 and for SAC on M4 the curves are still improving at 200,000, with no plateau, but only four checkpoints were measured (Fig. A2).
2. Supports the bound on the map-diversity explanation: under the pre-registered paired estimator, E2 changes the M1-M4 paired differences by at most two steps, so multi-map training does not close the held-out M4 gap in this design (Section 6.2).
3. Marks both blocks as exploratory: no threshold, no Holm correction, and no entry into the confirmatory P1-P6 tables.
4. Unsupported: no claim that the training budget is sufficient or insufficient, and no causal attribution of the held-out gap to training length.
5. Unsupported: no claim that map diversity does or does not solve generalization in general; E2 bounds only the effect of this ten-run rotation.
