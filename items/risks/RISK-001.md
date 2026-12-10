---
itemId: RISK-001
itemType: Risk
Hazard type: Functionality
Initial likelihood of occurrence (P1): Medium
Initial likelihood of harm (P2): High
Initial severity: High
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): High
Residual severity: High
itemIsRiskControlledBy: RQ-SYS-001, RQ-SYS-002, RQ-AI-001, RQ-AI-005, TC-016, TC-017
Risk acceptability: Acceptable
Benefit-risk decision: Accepted
---

# Missed detection of a pedestrian in the ego path

Foreseeable sequence of events: Camera DNN fails to detect pedestrian; no warning or braking; driver inattentive.

ISO 26262 HARA classification: S3 / E4 / C3.

## Item fields

### Hazard

Pedestrian not detected by camera perception

### Hazardous situation

Pedestrian crossing in front of the vehicle is not detected (false negative).

### Harm

Fatal or severe injury to pedestrian.

### Risk controls description

Controlled by RQ-SYS-001, RQ-SYS-002, RQ-AI-001, RQ-AI-005, TC-016, TC-017.

### Benefit-risk analysis

Residual risk remains in the upper region of the matrix because the severity of the harm cannot be reduced. It is accepted because the controls above reduce the probability as far as practicable, all control verifications pass, and the AEB pedestrian function avoids or mitigates many more pedestrian collisions in its ODD than it can cause (shadow-mode and Euro NCAP test evidence, TC-016 to TC-020).
