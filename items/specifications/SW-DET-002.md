---
itemId: SW-DET-002
itemType: Software Item Spec
itemHasParent: SW-ARCH-001
itemFulfills: RQ-SYS-001, RQ-SYS-003
---

# Detection post-processing

Confidence gating (threshold 0.35), greedy non-maximum suppression (IoU 0.5) and pinhole range estimation with adult (1.70 m) and child (1.10 m) height priors.

Source: src/aeb_pd/postprocess.py
