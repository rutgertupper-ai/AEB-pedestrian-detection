---
itemId: RISK-006
itemType: Risk
Hazard type: Functionality
Initial likelihood of occurrence (P1): Low
Initial likelihood of harm (P2): High
Initial severity: High
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): High
Residual severity: High
itemIsRiskControlledBy: RQ-SYS-004, SW-MON-003, TC-012
Risk acceptability: Acceptable
Benefit-risk decision: Accepted
---

# Processing latency exceeds budget

Foreseeable sequence of events: Inference overrun on SoC delays brake request beyond the reaction budget.

ISO 26262 HARA classification: S3 / E2 / C3.

## Item fields

### Hazard

Delayed brake request

### Hazardous situation

Pedestrian steps into path at short distance.

### Harm

Collision at higher impact speed.

### Risk controls description

Controlled by RQ-SYS-004, SW-MON-003, TC-012.

### Benefit-risk analysis

Residual risk remains in the upper region of the matrix because the severity of the harm cannot be reduced. It is accepted because the controls above reduce the probability as far as practicable, all control verifications pass, and the AEB pedestrian function avoids or mitigates many more pedestrian collisions in its ODD than it can cause (shadow-mode and Euro NCAP test evidence, TC-016 to TC-020).
