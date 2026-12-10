---
itemId: RISK-007
itemType: Risk
Hazard type: Security/Cyber
Initial likelihood of occurrence (P1): Low
Initial likelihood of harm (P2): Medium
Initial severity: High
Residual likelihood of occurrence (P1): Low
Residual likelihood of harm (P2): Medium
Residual severity: High
itemIsRiskControlledBy: RQ-AI-004, SW-SEC-001, TC-013
Risk acceptability: Acceptable
Benefit-risk decision: Accepted
---

# Tampered or corrupted model weights

Foreseeable sequence of events: Integrity check missing or bypassed; altered model suppresses or invents detections.

ISO 26262 HARA classification: UN R155 threat; cross-ref TARA.

## Item fields

### Hazard

Unauthorised modification of ML model

### Hazardous situation

Manipulated or corrupted model is loaded after an OTA update.

### Harm

Missed braking or phantom braking.

### Risk controls description

Controlled by RQ-AI-004, SW-SEC-001, TC-013.

### Benefit-risk analysis

Residual risk remains in the upper region of the matrix because the severity of the harm cannot be reduced. It is accepted because the controls above reduce the probability as far as practicable, all control verifications pass, and the AEB pedestrian function avoids or mitigates many more pedestrian collisions in its ODD than it can cause (shadow-mode and Euro NCAP test evidence, TC-016 to TC-020).
