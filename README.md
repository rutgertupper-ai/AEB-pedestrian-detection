# AEB Pedestrian Detection — synthetic demo project

A synthetic, safety-critical automotive AI project used to demonstrate Ketryx:
a camera-based pedestrian detector (DNN) that feeds Automatic Emergency
Braking (AEB), developed under ISO 26262, ISO 21448 (SOTIF) and
ISO/PAS 8800 (AI in road vehicles).

> **Synthetic content.** Everything in this repository (code, requirements,
> risks, data, results) was generated for a demonstration. It contains no
> Volkswagen Group code, data, requirements or results.

## What is in the repo

| Path | Contents |
|---|---|
| `items/requirements/` | 18 Requirements: 3 safety goals, 10 system requirements, 5 AI/ML requirements |
| `items/specifications/` | 16 Software Item Specs (architecture, DNN, tracker, arbiter, monitors, data tools) |
| `items/risks/` | 10 Risks with hazardous situation, harm, severity/likelihood and risk controls |
| `items/test-cases/` | 20 Test Cases: 16 automated (pytest) and 4 manual (proving ground, HIL, fleet) |
| `src/aeb_pd/` | Python implementation of the pipeline (preprocessing → detection → tracking → TTC → plausibility → arbiter, plus ODD/OOD/latency monitors) |
| `tests/` | pytest suite; each test is tagged with the Test Case it automates |
| `data/synthetic/` | Dataset manifest (2,400 frames), label audit, Euro NCAP-style scenario catalog, KPI results |
| `models/` | Placeholder model weights and signed model manifest |
| `tools/` | Data generator, traceability check, Ketryx ID sync, risk value remapper |
| `.github/workflows/ci.yml` | Runs checks and tests, builds a CycloneDX SBOM, reports to Ketryx |

All items are **Ketryx Git-based configuration items** (Markdown with front
matter). Ketryx creates the configuration items from these files and keeps a
Part 11 audit trail of every change.

## Traceability model

```
Safety goal (RQ-SG-*)
  └─ System / AI requirement (RQ-SYS-*, RQ-AI-*)      itemHasParent
       └─ Software Item Spec (SW-*)                    itemFulfills
            └─ Test Case (TC-*)                        itemTests
Risk (RISK-*)  ── itemIsRiskControlledBy ──> RQ / SW / TC
SW-*           ── itemIntroducesRisk ──────> RISK-*
```

Deliberate gaps (useful in a demo — the RTM and release checks flag them):

- `RQ-SYS-009` Driver notification has no test case
- `SW-HMI-001` Driver notification interface has no test case
- `RISK-009` Systematic labelling errors has no risk control linked

Run `python tools/check_items.py` to list them locally.

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
python tools/check_items.py
python -m pytest --junitxml=reports/junit.xml
python tools/generate_synthetic_data.py   # regenerates data/ and models/ (deterministic)
```

## Connecting to Ketryx

See [docs/KETRYX_SETUP.md](docs/KETRYX_SETUP.md).
