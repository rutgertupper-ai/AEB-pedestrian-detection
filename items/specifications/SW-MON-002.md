---
itemId: SW-MON-002
itemType: Software Item Spec
itemHasParent: SW-ARCH-001
itemFulfills: RQ-AI-003
---

# Out-of-distribution monitor

Energy score on detection logits, E = -T * logsumexp(z / T), with T = 1.0. Detections with E > -4.0 (calibrated on the validation split) are flagged OOD.

Source: src/aeb_pd/ood_monitor.py
