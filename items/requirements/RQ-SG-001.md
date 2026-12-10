---
itemId: RQ-SG-001
itemType: Requirement
---

# Safety goal: avoid unintended AEB full-braking intervention

The AEB pedestrian function shall not command full braking (> 4 m/s²) when no pedestrian is in the ego path.

- Classification: safety goal (ISO 26262-3), ASIL C
- Hazard: unintended deceleration leading to rear-end collision with following traffic
- Safe state: no camera-originated brake request; driver retains full longitudinal control
- Fault tolerant time interval: 200 ms
