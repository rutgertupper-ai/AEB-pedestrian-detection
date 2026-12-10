---
itemId: SW-SEC-001
itemType: Software Item Spec
itemHasParent: SW-ARCH-001
itemFulfills: RQ-AI-004
---

# Model integrity verification

At start-up, verifies the manifest signature and the SHA-256 hash of the model weights. Any failure raises IntegrityError and keeps the camera AEB function inactive.

Source: src/aeb_pd/integrity.py
