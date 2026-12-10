---
itemId: SW-FUS-001
itemType: Software Item Spec
itemHasParent: SW-ARCH-001
itemFulfills: RQ-SYS-006, RQ-SYS-007
---

# Radar/camera plausibility gate

Confirms a camera track against radar targets (1.5 m / 0.75 m gates). Camera-only confirmation requires confidence >= 0.90 and track age >= 5.

Source: src/aeb_pd/plausibility.py
