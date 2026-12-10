---
itemId: RQ-SYS-001
itemType: Requirement
itemHasParent: RQ-SG-002
---

# Daytime pedestrian detection performance

In daylight, the system shall detect pedestrians in or entering the ego path at 0.5-60 m with a recall of at least 99.0% on the release test set and the Euro NCAP CPFA/CPNA/CPLA day scenarios.

- Acceptance: recall_day >= 0.99 (see data/synthetic/kpi_results.json)
- Verification: automated KPI gate plus proving-ground track test
