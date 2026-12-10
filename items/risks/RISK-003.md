---
itemId: RISK-003
itemType: Risk
Hazard type: Functionality
Initial likelihood of occurrence (P1): High
Initial likelihood of harm (P2): High
Initial severity: High
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): High
Residual severity: High
itemIsRiskControlledBy: RQ-SYS-002, SW-PRE-001, TC-018
Risk acceptability: Acceptable
Benefit-risk decision: Accepted
---

# Reduced detection performance at night

Foreseeable sequence of events: Low contrast and sensor noise reduce detector recall; braking starts late.

ISO 26262 HARA classification: S3 / E3 / C3.

## Item fields

### Hazard

Insufficient perception performance in low light

### Hazardous situation

Pedestrian in dark clothing on unlit road at night.

### Harm

Severe injury to pedestrian.

### Risk controls description

Controlled by RQ-SYS-002, SW-PRE-001, TC-018.

### Benefit-risk analysis

Residual risk remains in the upper region of the matrix because the severity of the harm cannot be reduced. It is accepted because the controls above reduce the probability as far as practicable, all control verifications pass, and the AEB pedestrian function avoids or mitigates many more pedestrian collisions in its ODD than it can cause (shadow-mode and Euro NCAP test evidence, TC-016 to TC-020).
