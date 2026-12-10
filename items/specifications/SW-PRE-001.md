---
itemId: SW-PRE-001
itemType: Software Item Spec
itemHasParent: SW-ARCH-001
itemFulfills: RQ-SYS-001, RQ-SYS-002
---

# Image preprocessing

Normalises exposure to a target mean luminance of 0.45 with gain clamped to [0.5, 4.0] and removes radial lens distortion (Brown model, k1/k2).

Source: src/aeb_pd/preprocessing.py
