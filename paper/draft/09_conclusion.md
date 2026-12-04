# 9 Conclusion

We presented a simulation benchmark for single-vehicle target search and asked when a learned policy outperforms classical coverage planning under degraded detection and finite energy. The benchmark contributes a protocol: multiple maps, tiered scripted controllers, common random numbers, Kaplan-Meier time-to-find with censoring, and a frozen power analysis. The protocol was validated post hoc and is reported as such; it makes comparisons interpretable without certifying any baseline's optimality.

The empirical result is narrow and negative. On the training map the learned agents tie the full-information coverage planner; on the four held-out maps DQN is slower on all four and SAC on three of them, with the SAC difference on M2 indistinguishable; the largest differences are on M4 and M5. The failure analysis locates the loss in energy exhaustion and slow success rather than in step caps or structural failure, and the case evidence shows repeated sweeping of covered ground. That pattern is consistent with a local, immediate coverage reward and no global memory, but it is an explanation, not an identified mechanism.

The most direct repair did not help: on M4 and on the M5 arms that degrade it made success worse and censoring higher, and its failure cannot be attributed to reward shape alone. The negative result does not show that learning cannot work here; it shows that in this protocol, with this observation, training budget, and baseline set, learning has not earned a claim over coverage planning.

The claims are a usable evaluation protocol (K0), a tie on the training map (K1), slower held-out search (K2), an energy-dominated failure profile (K3a), and a consistent but unproven local-reward/no-memory explanation (K3b). Coverage planning remains the baseline to beat, and a learned policy should be compared with it under matched information. The protocol and its revision history are part of the contribution because they make the negative result checkable.

---

**Claim check (Section 9)**

1. Recovers K0: the protocol paragraph names the benchmark elements and states that validation was post hoc, without adding a new performance claim.
2. Recovers K1 and K2: the tie on the training map and the slower held-out search are restated without new numbers or a causal reading.
3. Recovers K3a: energy exhaustion and slow success, not structural failure, are named as the observed failure profile.
4. Recovers K3b: the local-reward, no-memory account is restated as an explanation, not as an identified mechanism.
5. Unsupported: no claim about learning in general, no real-sea claim, and no new numerical result is introduced.
