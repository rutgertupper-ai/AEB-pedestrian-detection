---
itemId: SW-DATA-001
itemType: Software Item Spec
itemFulfills: RQ-AI-001
---

# Training-data coverage checker (offline tool)

Reads the dataset manifest and reports the share of frames per ODD attribute against the minimum shares in RQ-AI-001. Runs in the data pipeline before each training run.

Source: src/aeb_pd/data_coverage.py
