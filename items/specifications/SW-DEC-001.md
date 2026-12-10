---
itemId: SW-DEC-001
itemType: Software Item Spec
itemHasParent: SW-ARCH-001
itemFulfills: RQ-SYS-005
---

# Time-to-collision and in-path assessment

Computes TTC = range / closing speed and predicts the lateral offset at impact. An object is in path if the predicted offset is within the ego half-width (0.95 m) plus a 0.5 m margin.

Source: src/aeb_pd/ttc.py
