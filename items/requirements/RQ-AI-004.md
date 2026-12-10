---
itemId: RQ-AI-004
itemType: Requirement
itemHasParent: RQ-SG-003
---

# Model integrity and configuration management

Only released, signed model versions shall be loaded. At start-up the system shall verify the model manifest signature and the SHA-256 hash of the weights, and shall refuse to activate the camera AEB function if either check fails (UN R155 cybersecurity, UN R156 software updates).
