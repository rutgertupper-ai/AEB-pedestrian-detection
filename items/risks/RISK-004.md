---
itemId: RISK-004
itemType: Risk
Hazard type: Data
Initial likelihood of occurrence (P1): Medium
Initial likelihood of harm (P2): High
Initial severity: High
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): High
Residual severity: High
itemIsRiskControlledBy: RQ-AI-001, RQ-SYS-003, TC-014, TC-004
Risk acceptability: Acceptable
Benefit-risk decision: Accepted
---

# Under-representation of children and mobility-aid users in training data

Foreseeable sequence of events: Training data does not cover the group; recall is lower than validated average.

ISO 26262 HARA classification: S3 / E3 / C3.

## Item fields

### Hazard

Biased training data for vulnerable road user groups

### Hazardous situation

Child or wheelchair user enters road; model performs worse on this group.

### Harm

Severe injury to vulnerable pedestrian.

### Risk controls description

Controlled by RQ-AI-001, RQ-SYS-003, TC-014, TC-004.

### Benefit-risk analysis

Residual risk remains in the upper region of the matrix because the severity of the harm cannot be reduced. It is accepted because the controls above reduce the probability as far as practicable, all control verifications pass, and the AEB pedestrian function avoids or mitigates many more pedestrian collisions in its ODD than it can cause (shadow-mode and Euro NCAP test evidence, TC-016 to TC-020).
