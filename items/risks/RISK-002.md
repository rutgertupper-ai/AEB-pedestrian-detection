---
itemId: RISK-002
itemType: Risk
Hazard type: Functionality
Initial likelihood of occurrence (P1): Medium
Initial likelihood of harm (P2): Medium
Initial severity: High
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): Medium
Residual severity: High
itemIsRiskControlledBy: RQ-SYS-006, RQ-SYS-007, SW-FUS-001, TC-008, TC-020
Risk acceptability: Acceptable
Benefit-risk decision: Accepted
---

# Unintended full braking (phantom braking)

Foreseeable sequence of events: False-positive detection passes to arbiter; full brake requested; following vehicle cannot stop.

ISO 26262 HARA classification: S2 / E4 / C3 -> ASIL C.

## Item fields

### Hazard

Unintended brake request from camera perception

### Hazardous situation

Vehicle decelerates hard without an obstacle while followed closely.

### Harm

Rear-end collision, injury to occupants of both vehicles.

### Risk controls description

Controlled by RQ-SYS-006, RQ-SYS-007, SW-FUS-001, TC-008, TC-020.

### Benefit-risk analysis

Residual risk remains in the upper region of the matrix because the severity of the harm cannot be reduced. It is accepted because the controls above reduce the probability as far as practicable, all control verifications pass, and the AEB pedestrian function avoids or mitigates many more pedestrian collisions in its ODD than it can cause (shadow-mode and Euro NCAP test evidence, TC-016 to TC-020).
