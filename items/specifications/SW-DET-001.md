---
itemId: SW-DET-001
itemType: Software Item Spec
itemHasParent: SW-ARCH-001
itemFulfills: RQ-SYS-001, RQ-SYS-002, RQ-SYS-003
itemIntroducesRisk: RISK-001, RISK-003, RISK-004, RISK-008
---

# Pedestrian detector DNN (pd-net 1.0.0)

Single-stage, anchor-free detector with a ResNet-18 backbone, quantised to INT8 for the camera SoC. Input 1920x1080 RGB from front camera FC-GEN3, output pedestrian boxes with confidence and class logits.

Model card and hash: models/model_manifest.json
