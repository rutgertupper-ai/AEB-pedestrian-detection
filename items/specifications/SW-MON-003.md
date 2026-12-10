---
itemId: SW-MON-003
itemType: Software Item Spec
itemHasParent: SW-ARCH-001
itemFulfills: RQ-SYS-004
---

# Latency watchdog

Supervises per-stage budgets (capture 15, preprocess 8, inference 45, postprocess 7, tracking 10, decision 5 ms) and the 100 ms end-to-end budget. Requests DEGRADED after 3 consecutive end-to-end violations.

Source: src/aeb_pd/watchdog.py
