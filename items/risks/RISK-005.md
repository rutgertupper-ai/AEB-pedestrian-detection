---
itemId: RISK-005
itemType: Risk
Hazard type: Functionality
Initial likelihood of occurrence (P1): Medium
Initial likelihood of harm (P2): Medium
Initial severity: High
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): Medium
Residual severity: High
itemIsRiskControlledBy: RQ-SYS-008, RQ-SYS-009, SW-MON-001, TC-010, TC-019
Risk acceptability: Acceptable
Benefit-risk decision: Accepted
---

# Undetected camera blockage or adverse weather

Foreseeable sequence of events: ODD exit not recognised; driver relies on a function that cannot detect pedestrians.

ISO 26262 HARA classification: S3 / E3 / C2.

## Item fields

### Hazard

Loss of camera function not detected

### Hazardous situation

Camera view blocked by dirt, snow or heavy rain while the function remains active.

### Harm

Severe injury to pedestrian.

### Risk controls description

Controlled by RQ-SYS-008, RQ-SYS-009, SW-MON-001, TC-010, TC-019.

### Benefit-risk analysis

Residual risk remains in the upper region of the matrix because the severity of the harm cannot be reduced. It is accepted because the controls above reduce the probability as far as practicable, all control verifications pass, and the AEB pedestrian function avoids or mitigates many more pedestrian collisions in its ODD than it can cause (shadow-mode and Euro NCAP test evidence, TC-016 to TC-020).
