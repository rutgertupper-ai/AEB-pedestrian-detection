---
itemId: SW-ARCH-001
itemType: Software Item Spec
itemFulfills: RQ-SG-001, RQ-SG-002, RQ-SG-003
---

# Perception and decision architecture

Pipeline running on the front camera ECU at 20 Hz:

1. Image preprocessing (SW-PRE-001)
2. Pedestrian detector DNN pd-net (SW-DET-001) and post-processing (SW-DET-002)
3. Multi-object tracking (SW-TRK-001)
4. TTC and in-path assessment (SW-DEC-001)
5. Radar plausibility gate (SW-FUS-001)
6. AEB arbiter (SW-DEC-002) sending the request to the brake controller

Supervision runs in parallel: ODD monitor (SW-MON-001), OOD monitor (SW-MON-002), latency watchdog (SW-MON-003) and model integrity check at start-up (SW-SEC-001). Offline tooling: SW-DATA-001, SW-DATA-002, SW-VAL-001.

Source: src/aeb_pd/
