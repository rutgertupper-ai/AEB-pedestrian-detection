---
itemId: SW-MON-001
itemType: Software Item Spec
itemHasParent: SW-ARCH-001
itemFulfills: RQ-SYS-008
---

# ODD and sensor-health monitor

Per-frame checks for blocked pixel fraction, mean luminance, Laplacian sharpness, and rain/fog flags from the rain-light sensor. Outputs NOMINAL, DEGRADED or UNAVAILABLE with reasons.

Source: src/aeb_pd/odd_monitor.py
