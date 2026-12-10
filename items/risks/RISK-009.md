---
itemId: RISK-009
itemType: Risk
Hazard type: Data
Initial likelihood of occurrence (P1): Low
Initial likelihood of harm (P2): High
Initial severity: High
---

# Systematic labelling errors in training data

Foreseeable sequence of events: Annotation guideline ambiguity produces consistent label errors; model learns them.

ISO 26262 HARA classification: Open - risk control not yet linked.

## Item fields

### Hazard

Incorrect ground-truth labels

### Hazardous situation

Model trained on mislabelled pedestrians in a specific condition.

### Harm

Missed detection in the affected condition.
