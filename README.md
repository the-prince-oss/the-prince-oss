# Prince (`the-prince-oss`)

Software developer working on **open-source supply-chain security**, **compliance tooling**, and **full-stack web applications**. Currently contributing to **OpenSSF** projects (`darnit`, `wg-bear`) and **Meshery**, and applying for **LFX Mentorship 2027** and **GSoC 2027**.

---

## Featured Work

### [bear-inherited-risk-pilot](https://github.com/the-prince-oss/bear-inherited-risk-pilot) — OpenSSF WG BEAR Pilot
Reproducible Python pilot measuring inherited supply-chain risk across transitive dependency graphs (`deps.dev/v3`, OpenSSF Scorecard, and `osv.dev/v1/querybatch`) with CycloneDX 1.5 SBOM export.

- **Engineering:** Python standard library only (`0` runtime dependencies), `33` passing unit tests, GitHub Actions CI green on Python `3.10–3.12`.
- **Empirical Snapshot:** Evaluated `24` candidate roots (`8` PyPI, `8` npm, `8` Go), resolving `14` full graphs (`570` unique package versions, `321` unique GitHub repos) while explicitly logging `10` unresolved roots (`8` Go modules, `pypi:fastapi`, `npm:eslint`) in `meta.skipped_roots`.
- **Key Findings ([`reports/report.md`](https://github.com/the-prince-oss/bear-inherited-risk-pilot/blob/main/reports/report.md) · [`data/sboms/`](https://github.com/the-prince-oss/bear-inherited-risk-pilot/tree/main/data/sboms)):**
  - `5/8` strong roots (Scorecard `>= 7.0`) still inherit weak dependencies (`< 5.0`), and `100%` (`251/251`) of weak-dependency inheritances in the snapshot carried `0` OSV advisories.
  - Separating `1`-PR automatable checks (`SAST`, `Pinned-Dependencies`, `Token-Permissions`) from maintainer-capacity checks (`CII-Best-Practices`, `Fuzzing`, `Branch-Protection`, `Code-Review`) accounts for `35.9%` vs. `63.7%` of failing npm checks.
  - Depth stratification (`d<=1` to `full`) shows stopping at direct dependencies misses `86.6%` (`174/201`) of unique weak dependencies.

---

## Open-Source Contributions

| Project | Contribution | Scope | Status |
|---|---|---|---|
| **OpenSSF Darnit** (`darnitdevorg/darnit`) | [PR #884](https://github.com/darnitdevorg/darnit/pull/884) | Decode `gh` and `exec` subprocess output as UTF-8 | Open |
| **OpenSSF Darnit** (`darnitdevorg/darnit`) | [PR #894](https://github.com/darnitdevorg/darnit/pull/894) | Architecture documentation updates (review addressed) | Open |
| **OpenSSF Darnit** (`darnitdevorg/darnit`) | [PR #1001](https://github.com/darnitdevorg/darnit/pull/1001) | Standardize UTF-8 subprocess text decoding via `run_text` | Open |
| **OpenSSF Darnit** (`darnitdevorg/darnit`) | [PR #1038](https://github.com/darnitdevorg/darnit/pull/1038) | Unify default framework resolution across CLI, merger, and agent | Open |
| **OpenSSF WG BEAR** (`ossf/wg-bear`) | [Issue #95](https://github.com/ossf/wg-bear/issues/95) | Empirical pilot findings on OSV blind spots & `deps.dev` Go gap | Open |
| **OpenSSF WG BEAR** (`ossf/wg-bear`) | [Issue #73](https://github.com/ossf/wg-bear/issues/73#issuecomment-7659417295) | Depth-stratified (`d<=1..4` vs. `full`) truncation dataset | Commented |
| **OpenSSF WG BEAR** (`ossf/wg-bear`) | [Issue #77](https://github.com/ossf/wg-bear/issues/77#issuecomment-7660021886) | Q1 automatable vs. capacity breakdown (`265` scored repos) | Commented |
| **Meshery** (`meshery/meshery`) | [PR #25240](https://github.com/meshery/meshery/pull/25240) | Nullish and invalid input guards for multi-context utilities | Open (Approved) |
| **Meshery** (`meshery/meshery`) | [PR #25366](https://github.com/meshery/meshery/pull/25366) | Numeric and pre-release version sorting (E2E tests passed) | Open |

---

## Tech Stack

| Area | Technologies |
|---|---|
| **Languages** | Python, JavaScript, SQL |
| **Frontend** | React.js, HTML, CSS |
| **Backend** | Node.js, Express.js |
| **Databases** | PostgreSQL, MongoDB |
| **Core CS** | Data Structures, Algorithms, Problem Solving |
| **Tooling** | Git, GitHub, VS Code, Linux / macOS |

---

## Contact

- **GitHub:** [github.com/the-prince-oss](https://github.com/the-prince-oss)
- **Email:** [pks.official09@gmail.com](mailto:pks.official09@gmail.com)
