# 9 Conclusion

We presented a simulation benchmark for single-vehicle target search and asked when a learned policy outperforms classical coverage planning under degraded detection and finite energy. The benchmark contributes a protocol: multiple maps, tiered scripted controllers, common random numbers, Kaplan-Meier time-to-find with censoring, and a frozen power analysis. The protocol was validated post hoc and is reported as such; it makes comparisons interpretable without certifying any baseline's optimality.

The empirical result is narrow and negative. On the training map the learned agents tie the full-information coverage planner; on maps whose geometry or scale was not trained they are slower, largest on the held-out maps. The failure analysis locates the loss in energy exhaustion and slow success rather than in step caps or structural failure, and the case evidence shows repeated sweeping of covered ground. That pattern is consistent with a local, immediate coverage reward and no global memory, but it is an explanation, not an identified mechanism.

We then tested the most direct repair: global coverage memory plus a frontier-based potential. It did not help: on held-out maps it made success worse and censoring higher, and its failure cannot be attributed to reward shape alone. The negative result does not show that learning cannot work here; it shows that in this protocol, with this observation, training budget, and baseline set, learning has not earned a claim over coverage planning.

The claims are a usable evaluation protocol (C0), a tie on the training map (C1), slower held-out search (C2), an energy-dominated failure profile (C3a), and a consistent but unproven local-reward/no-memory explanation (C3b). Coverage planning remains the baseline to beat, and a learned policy should be compared with it under matched information. The protocol and its revision history are part of the contribution because they make the negative result checkable.

---

**Claim check (Section 9)**

1. Recovers C0: the protocol paragraph names the benchmark elements and states that validation was post hoc, without adding a new performance claim.
2. Recovers C1 and C2: the tie on the training map and the slower held-out search are restated without new numbers or a causal reading.
3. Recovers C3a: energy exhaustion and slow success, not structural failure, are named as the observed failure profile.
4. Recovers C3b: the local-reward, no-memory account is restated as an explanation, not as an identified mechanism.
5. Unsupported: no claim about learning in general, no real-sea claim, and no new numerical result is introduced.
