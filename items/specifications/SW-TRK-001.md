---
itemId: SW-TRK-001
itemType: Software Item Spec
itemHasParent: SW-ARCH-001
itemFulfills: RQ-SYS-005
itemIntroducesRisk: RISK-010
---

# Multi-object tracker

Alpha-beta filter per track (alpha 0.6, beta 0.3, dt 50 ms) with greedy gated association (2.0 m longitudinal, 1.0 m lateral). Tracks are deleted after 3 consecutive misses. Provides range, lateral offset, range rate and track age.

Source: src/aeb_pd/tracker.py
