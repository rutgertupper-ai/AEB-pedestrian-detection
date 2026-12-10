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
