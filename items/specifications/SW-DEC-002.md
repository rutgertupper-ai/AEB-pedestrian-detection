---
itemId: SW-DEC-002
itemType: Software Item Spec
itemHasParent: SW-ARCH-001
itemFulfills: RQ-SYS-005, RQ-SYS-008, RQ-SYS-010
itemIntroducesRisk: RISK-002
---

# AEB request arbiter

Implements the FCW / partial / full braking cascade. Full braking requires plausibility (SW-FUS-001), ODD state NOMINAL and no OOD flag; otherwise it is downgraded to partial braking. Driver override and UNAVAILABLE state suppress all requests.

Source: src/aeb_pd/arbiter.py
