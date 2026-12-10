---
itemId: RISK-008
itemType: Risk
Hazard type: Functionality
Initial likelihood of occurrence (P1): Medium
Initial likelihood of harm (P2): Medium
Initial severity: High
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): Medium
Residual severity: High
itemIsRiskControlledBy: RQ-AI-003, SW-MON-002, TC-011
Risk acceptability: Acceptable
Benefit-risk decision: Accepted
---

# Out-of-distribution input misclassified as pedestrian

Foreseeable sequence of events: Detector fires with high confidence on unfamiliar input; full brake requested.

ISO 26262 HARA classification: SOTIF triggering condition (ISO 21448).

## Item fields

### Hazard

False pedestrian detection on unfamiliar input

### Hazardous situation

Billboard with a printed person, reflection or costume in front of the vehicle.

### Harm

Rear-end collision.

### Risk controls description

Controlled by RQ-AI-003, SW-MON-002, TC-011.

### Benefit-risk analysis

Residual risk remains in the upper region of the matrix because the severity of the harm cannot be reduced. It is accepted because the controls above reduce the probability as far as practicable, all control verifications pass, and the AEB pedestrian function avoids or mitigates many more pedestrian collisions in its ODD than it can cause (shadow-mode and Euro NCAP test evidence, TC-016 to TC-020).
