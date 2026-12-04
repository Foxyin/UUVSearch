# Appendix A Platform and test facilities

This appendix records the prototype and the test facilities that motivated the simulation study; none of its content was used to produce a result in the paper. All experiments reported here are simulation experiments, and the vehicle was not deployed during them. The values in Table A1 are compiled from course-project design records and photographs. They are background information, not measurements: dimensions, mass, endurance, and thrust are recorded as estimates in the source documents and are marked accordingly; where a source states no value, the table says "not specified" instead of filling the gap.

Table A1. Prototype and facility parameters. "Estimate" marks a value recorded in the design materials but not verified on the vehicle; "module spec" marks a manufacturer or module figure quoted in the design record; "not specified" means that no value appears in the source materials. The simulator sonar range is 90 m; the platform ranging module covers 2 m.

| Item | Value | Basis |
|---|---|---|
| Length | approximately 1.0 m | estimate |
| Maximum diameter | approximately 0.2 m | estimate |
| Mass in air | approximately 15 kg | estimate |
| Propulsion | two main and two vertical thrusters | design record |
| Single-thruster thrust | not specified in the source materials | not specified |
| Speed | 0.5 and 1.0 m/s; tests at 0.5 m/s | design record |
| Endurance | 12 V, 5,000 mAh battery, approximately 4 h; sortie limit 40 min | estimate |
| Sonar range | 5 to 200 cm | module spec |
| Sonar frequency | not specified in the source materials | not specified |
| Sonar beam and accuracy | 15 degree beam; plus or minus 1 cm; 7 ms response | module spec |
| Depth | pool tests to 1.8 m; depth sensor range 0 to 10 m | facility record / module spec |
| Compute | Jetson Orin Nano Super, 8 GB | module spec |
| Indoor pool | 10 by 5 by 2 m; water depth 1.8 m | facility record |
| Canvas tank | 2 by 1 by 1.5 m; water depth 1.2 m | facility record |

The platform is a small twin-main, twin-vertical-thruster vehicle built around a Raspberry Pi 4B companion computer, an STM32F103 control board, and a Jetson Orin Nano Super edge unit. The vehicle's navigation and sensing chain is consistent with a short-range laboratory platform: a nine-axis attitude sensor and a depth sensor provide pose and depth, an ultrasonic ranging module provides forward and downward short-range distance, and a camera provides the only rich exteroceptive channel. The design record does not document a navigation-grade localization solution, so the platform cannot reproduce the simulator's grid pose; this is one reason the experiments are run in simulation rather than on the vehicle. The gap between this platform's 2 m sonar range and the simulator's 90 m is large; the platform is included as hardware context and is not the modeled vehicle, and no calibration between the two is claimed. The four photographs in the archive show the prototype in the canvas tank, the indoor pool from the deck, the Jetson unit, and the smaller tank; they are included to make the hardware context concrete, not to support an experimental claim.

---

**Claim check (Appendix A)**

1. Supports no claim: this appendix is background and is not evidence for C0, C1, C2, C3a, or C3b.
2. Unsupported here: no value in Table A1 is an instrument reading, and the text does not present any as one.
3. Unsupported here: no real-sea or field-validation claim; the facilities are laboratory records only.
4. Unsupported here: the photographs are not evidence of search performance or detection accuracy.
5. Boundary: "not specified" entries are genuine gaps in the source materials, not estimated values.
