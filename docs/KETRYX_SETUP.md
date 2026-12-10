# Connecting this repository to a Ketryx project

## 1. Push the repository to GitHub

```bash
cd vwg-aeb-pedestrian-detection
git remote add origin https://github.com/<org>/vwg-aeb-pedestrian-detection.git
git push -u origin main
```

If the repository is private, set up repository authentication in Ketryx for
GitHub before step 2 (Ketryx docs: Integrations → GitHub).

## 2. Create the Ketryx project

In the Ketryx demo environment: **Projects → Create project**.

| Setting | Value |
|---|---|
| Name | `VWG - AEB Pedestrian Detection (synthetic)` |
| Repository URL | `https://github.com/<org>/vwg-aeb-pedestrian-detection` |
| Main branch | `main` |
| Release ref pattern | `refs/tags/v#` |
| Git-based item glob patterns | `items/**/*.md` |
| Jira | not needed |

Click **Create project**. Ketryx scans the repo and creates 64 items
(18 Requirements, 16 Software Item Specs, 10 Risks, 20 Test Cases).
Git-based items are read-only in Ketryx, start in **Resolved**, and move to
**Closed** once approved.

## 3. Align the risk configuration

Git-based risks are read-only in Ketryx, and their select fields must use the
options of the project's risk configuration. The files are aligned with the
Ketryx demo environment's 3-level scale:

- Likelihood of occurrence (P1), likelihood of harm (P2), severity: Low, Medium, High
- Hazard type: Functionality, Data, Security/Cyber
- Risk acceptability: Acceptable / Not acceptable; Benefit-risk decision: Accepted

Hazard, Hazardous situation, Harm, Risk controls description and Benefit-risk
analysis are rich-text fields, so they are written as `###` headings under
`## Item fields` in the body, not in the front matter. Total probability,
risk evaluation and initial/residual acceptability are calculated by Ketryx
from the matrices.

High-severity risks stay "Not acceptable" in the residual matrix (severity is
not reduced by the controls) and are accepted through a benefit-risk analysis.
RISK-009 has no risk control and no benefit-risk acceptance on purpose.

If you use another project with a different scale, edit `MAPPING` in
`tools/remap_risk_values.py` and run it.

## 4. Create an API key and GitHub settings

1. Ketryx: **Organization → API keys → Create**, with permission to report
   builds and read items for this project. Copy the `KXTK_...` token.
2. Copy the project ID (`KXPRJ...`) from the project's settings or URL.
3. GitHub repo: **Settings → Secrets and variables → Actions**
   - Secret `KETRYX_API_KEY` = the token
   - Variable `KETRYX_PROJECT_ID` = the project ID
   - Variable `KETRYX_URL` = the demo environment base URL (omit for `https://app.ketryx.com`)

## 5. Link automated tests to Ketryx items

Ketryx links automated results by Ketryx item ID, which exists only after
the first scan. Generate the map once:

```bash
export KETRYX_URL=https://<demo-env> KETRYX_API_KEY=KXTK_... KETRYX_PROJECT_ID=KXPRJ...
python tools/sync_ketryx_ids.py
git add ketryx-id-map.json && git commit -m "Map test cases to Ketryx IDs" && git push
```

If the script can't match items in your environment, open each Test Case in
Ketryx and fill `ketryx-id-map.json` by hand (`"TC-008": "KXITM..."`).

## 6. Create a version and release build

1. Ketryx: create version **1.0.0** in the project.
2. Tag and push:

   ```bash
   git tag v1.0.0 && git push origin v1.0.0
   ```

3. CI runs the tests, generates the CycloneDX SBOM and reports both to the
   version that `refs/tags/v#` resolves to the tagged commit.

## 7. What to show

- **Traceability matrix:** safety goals → requirements → specs → tests, with
  the three deliberate gaps (`RQ-SYS-009`, `SW-HMI-001`, `RISK-009`).
- **Risk management:** 10 ISO 26262/SOTIF/ISO 8800-style risks and controls.
- **Test management:** 16 automated results from CI; 4 manual Test Cases
  (`TC-017`…`TC-020`) that need Test Executions in the release test plan.
- **SBOM:** onnxruntime, OpenCV, NumPy, PyYAML with vulnerability triage.
- **Release readiness:** release checks blocked until gaps are closed,
  manual tests are executed and items are approved.
- **Change control:** edit a requirement in Git (e.g. tighten RQ-SYS-004 to
  80 ms), push, and show the new item revision and impact on linked items.
