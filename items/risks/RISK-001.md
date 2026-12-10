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
