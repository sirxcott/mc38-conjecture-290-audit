# MC38 Computational Study — Combined QA & Synthesis Brief

*Public version. Companion to [README.md](README.md) and the [supplier audit table](data/mc38_supplier_audit_23_studies.csv).*
**Date:** Dec 18, 2026 · **Budget:** $0 (public data only; no lab or Anthropic contact)
**Prepared by:** Scott Privette · Sir Xcott Enterprises LLC
**Basis:** Study 1 (cell-of-origin literature check), Study 2 (literature and cell-bank supplier audit, 23 studies), and a QA cross-check reconciling the two
**Target Conjecture:** [Claude Conjectures #290](https://conjectures.claude.com/genome-gazing/290)

## 1. Overall Verdict
- **QA Verdict on Study 1 + Study 2:** **PASS** (both stayed within scope, budget, and evidence discipline; two cross-study items reconciled below).
- **Hypothesis 1 — "MC38" covers multiple unrelated tumors:** **STRENGTHENED.** Independent primary papers (Schrörs 2023, Zhong 2020, Brennick 2021, Efremova 2018, Agalioti 2017, Wang 2021) corroborate deep genetic divergence across MC38 stocks, while Conjectures #290 reports 665/666 non-Kras/Trp53 markers unique to one group and 1.3% germline divergence (100/7,442 sites) between Groups A and B.
- **Hypothesis 2 — Groups A–C specifically are sarcomas:** **LEFT UNRESOLVED.** The 46–57% C>A spectrum points to a PAH/bulky-adduct carcinogen class, not a tissue (MCA-induced gliomas CT-2A/GL261 show the same C>A signature and mesenchymal differentiation per Iorgulescu 2023; Zhong 2020 attributed MC38's C>A excess to DMH). Low intestinal expression (0–13%) is negative evidence from a partly circular panel; no published positive fibroblast/sarcoma marker values (`Col1a1`, `Pdgfra`, `Vim`, `Acta2`, `Fap`) for Groups A–C were found; the "391 shared mutations with two sarcoma lines" stays `UNKNOWN`.
- **Hypothesis 3 — Rare 4th tumor is the original Colon 38:** **PLAUSIBLE LEAD, WEAKLY SUPPORTED.** Only group with `Apc` nonsense mutations (catalog call), 91% C>T spectrum, and strong `Epcam`/`Gpa33`/`Axin2`, but rests on 2 RNA-seq studies (`GSE165889` Huang 2022 Kerafast/Duke; `PRJNA1378553`/`GSE313112` Fischl 2025/2026 NCI stock) plus 1 expression-array-only match (`GSE203597` Tomita/Niwa 2022/2023, `Apc` genotype unknown), with no WGS or histology.

## 2. QA Cross-Checks (Reconciled Dec 18, 2026)
1. **Schrörs MC38-K / MC38-L Group A mapping (Study 1: `UNKNOWN` vs. Study 2: `INFERRED Group A`):** Reconciled directly against Conjectures #290 line 61 & ref. 3. The Conjectures entry *does* treat Schrörs' Kerafast and Leiden stocks as "two stocks of A" (strand-bias analysis and 0/12,221 germline control), while Schrörs et al. (2023) itself never assigned A/B/C labels. Final label: **INFERRED Group A (catalog-derived)**, not primary-paper confirmed.
2. **NCBI reCAPTCHA & GEO/BioProject gaps:** Study 1 hit an NCBI reCAPTCHA on Dec 18 and properly did not bypass it, relying on a secondary mirror (`usebiotransfer.org`) for `GSE313112` and leaving `GSE203597` `UNKNOWN`. Study 2 independently verified the primary records (`GSE165889` = Huang 2022; `PRJNA1378553`/`GSE313112` = Fischl 2025 preprint / 2026 Storm Therapeutics deposit; `GSE203597` = Tomita/Niwa 2022/2023 array-only).
3. **Study 1's CAF marker citation (`PMC13625475`):** Independently verified live — Jiang et al., *J Hematol Oncol* 2026 Sep 29;19:78 (`doi:10.1186/s13045-026-01845-z`).

## 3. Supplier & Cell-Bank Reality (Study 2 Synthesis)
- **Cellosaurus `CVCL_B288`** groups multiple providers under one RRID; **"MC38" is a label, not a stock-level identity.**
- **Kerafast is not a reliable shortcut to Group A:** Conjectures maps Schrörs' Kerafast stock (MC38-K) to Group A, yet also maps Kerafast-sourced Huang et al. (2022, `GSE165889`) to the 4th tumor.
- **Confirmed marker anchors:** Wang et al. (2021) `Ptpn11` G503V → Group A (`INFERRED`); Agalioti et al. (2017) `Kras` G13R and Brennick et al. (2021) `MC38-FABF` → Group C (`INFERRED`).
- **Confirmed citation conflict:** Jiang et al. (2025, `PMID 39920102`) cites `ATCC CRL-2639` for MC38, which ATCC lists as `CT26.CL25` (documentation discrepancy, not proof of vial contents).
- **Unmapped gaps:** No source lab securely matched to **Group B**; **MilliporeSigma `SCC172`** stays group-unknown; the **20 unassigned studies** lack a public run-level crosswalk.

## 4. Highest-Value Next Steps (No Spend / Optional Partner Track)
1. **Best $0 computational next step (if a partner has WGS):** Polak et al. (2015) chromatin-accessibility test correlating per-group 1 Mb WGS mutation density against mouse ENCODE intestinal epithelium vs. connective-tissue/fibroblast epigenomes, controlling for PAH signature.
2. **Definitive wet-lab validation (requires an eligible 501(c)(3)/academic partner):** Obtain authenticated vials representing A, B, C, and the 4th tumor; run STR + WGS, pan-cytokeratin/`EPCAM`/`CDH17` vs. vimentin/SMA/desmin IHC, same-batch RNA-seq against fibroblast + intestinal panels with bona-fide MCA sarcoma and normal colon controls, and identify/re-sequence the two unnamed "sarcoma" lines behind the 391-mutation claim.

## 5. Public Fibroblast vs. Intestinal Marker Expression Check (added Dec 18, 2026)
**Scope:** $0, public processed tables only (GEO FTP supplementary files and series matrices, publisher supplements via Springer static content). No raw reads, no alignment, no CAPTCHA bypass, no sign-ins. Script: [`scripts/mc38_marker_expression.py`](scripts/mc38_marker_expression.py). Outputs: [`data/mc38_marker_expression_long.csv`](data/mc38_marker_expression_long.csv), [`data/mc38_marker_expression_summary.csv`](data/mc38_marker_expression_summary.csv), [`data/mc38_marker_contrast.csv`](data/mc38_marker_contrast.csv), `mc38_marker_expression.json` (not redistributed). Only untreated/control samples used. Means across replicates.

### 5.1 Datasets checked
| Dataset | Source / stock | Sample type (control) | Unit | Usable table? |
|---|---|---|---|---|
| `GSE165889` | Huang et al. 2022, Kerafast/Duke; 4th-tumor candidate (INFERRED) | **In vivo** subcutaneous MC38 tumors, NTC n=3 (host stroma present) | GEO "value", Cuffdiff v2.2.1 abundance; unit not stated (INFERRED FPKM) | CONFIRMED (from `GSE165889_RAW.tar`) |
| `GSE203597` | Tomita/Niwa 2022/2023; 4th-tumor candidate (INFERRED, expression only) | **In vivo** subcutaneous MC38 tumors, WT hosts n=4 (host stroma present) | Agilent processed signal intensity | CONFIRMED (series matrix + GPL21163 annotation) |
| `GSE313112` | Fischl et al. 2025/2026, NCI stock; 4th-tumor candidate (INFERRED) | **In vivo** MC38 tumours + blood | none | **UNKNOWN**: only strand-specific bigWig tracks; no gene-level table (RAW.tar 16 GB not downloaded) |
| Zhong et al. 2020, Additional file 4 (Table S3) | MC38 from Ribas lab, UCLA; group UNKNOWN | **In vitro** cultured MC38 cells n=3 **and** **in vivo** subcutaneous tumors n=2 | TPM | CONFIRMED |
| `GSE195710`, `GSE297011`, `GSE297452`, `GSE328719`, `GSE324386`, `GSE276964`, `GSE244139` | Various depositor stocks; group UNKNOWN | **In vitro** cultured MC38 cells, controls | FPKM (GSE297011 file says FPKM, GEO text says RPKM), CPM derived from raw counts (GSE324386), normalized log2 (GSE276964), log-scale "normalized counts" (GSE244139, INFERRED log2) | CONFIRMED |
| Schrörs et al. 2023 (MC38-K/MC38-L) | INFERRED Group A (catalog) | cell lines | none retrieved | **UNKNOWN**: PMC supplement links returned reCAPTCHA (not bypassed); the BioStudies S-EPMC10030996 mirror holds supplements of unrelated papers; PRJEB56522 has raw reads only |
| Efremova et al. 2018 | group UNKNOWN | cell line and in vivo tumors | none retrieved | **UNKNOWN**: `GSE93018` supplements are SNP-array CEL/CNA files only; Supplementary Data 1–4 are mutation/neoantigen lists |

### 5.2 Key mean expression (selected markers)
| Dataset | Context | Vim | S100a4 | Col1a1 | Col3a1 | Fn1 | Epcam | Krt8 | Gpa33 | Cdh17 |
|---|---|---|---|---|---|---|---|---|---|---|
| Zhong 2020 cells (TPM) | in vitro | 2045 | 1876 | 7.8 | 194 | 375 | 0.003 | 0.12 | 0.043 | 0.067 |
| Zhong 2020 tumors (TPM) | in vivo | 3008 | 698 | 1322 | 1739 | 740 | 1.04 | 0.98 | 0.03 | 0.39 |
| GSE195710 (FPKM) | in vitro | 864 | 39.8 | 1.01 | 67.2 | 21.9 | 0 | 0.031 | 0 | 0 |
| GSE297011 (FPKM/RPKM) | in vitro | 579 | 101 | 2.0 | 75.7 | 50.7 | 0 | 0.059 | 0.022 | 0.004 |
| GSE297452 (FPKM) | in vitro | 177 | 82.3 | 0.023 | 0.013 | 551 | NA | 0.01 | 0.007 | 0.013 |
| GSE328719 (FPKM) | in vitro | 1262 | 615 | 0.063 | 98.8 | 95.3 | 0.85 | 3.22 | 0.33 | 0.081 |
| GSE324386 (derived CPM) | in vitro | 4047 | 77.7 | 63.6 | 289 | 205 | 0.003 | 0.043 | 0.03 | 0.011 |
| GSE276964 (2^log2) | in vitro | 2685 | 149 | 0.22 | 874 | 1730 | 0.035 | 0.035 | 0.067 | 0.053 |
| GSE165889 (abundance) | in vivo, 4th-tumor candidate | 4052 | NA | 3516 | 1921 | 7185 | 9883 | 5979 | 1011 | 3.5 |
| GSE203597 (array intensity) | in vivo, 4th-tumor candidate | 29546 | 18588 | 44917 | 419 | 1794 | 2493 | 26489 | 4164 | 6.7 |

GSE244139 is on a log scale (Vim 11.26, S100a4 8.38, Col3a1 6.79 vs. floor −0.79; Epcam −0.49, Krt8 0.53, Cdh17 −0.79) and shows the same direction. NA = gene absent from that table.

### 5.3 Within-sample contrast: log2( (Vim+1) / (mean(Epcam, Krt8)+1) )
| Dataset | Context | n | Mean log2 | Range |
|---|---|---|---|---|
| GSE165889 (4th-tumor candidate) | in vivo | 3 | −0.96 | −1.32 to −0.70 |
| GSE203597 (4th-tumor candidate) | in vivo | 4 | 1.00 | 0.28 to 2.15 |
| Zhong 2020 cells | in vitro | 3 | 10.91 | 10.89 to 10.92 |
| Zhong 2020 tumors | in vivo | 2 | 10.55 | 10.54 to 10.56 |
| GSE195710 | in vitro | 3 | 9.74 | 9.71 to 9.76 |
| GSE297011 | in vitro | 3 | 9.14 | 9.04 to 9.27 |
| GSE297452 | in vitro | 3 | 7.45 | 7.35 to 7.64 |
| GSE328719 | in vitro | 4 | 8.70 | 8.63 to 8.78 |
| GSE324386 | in vitro | 18 | 11.92 | 11.26 to 12.39 |
| GSE276964 | in vitro | 3 | 16.21 | 16.19 to 16.23 |
| GSE244139 | in vitro | 2 | 11.15 | 10.90 to 11.41 |

Cross-platform magnitudes are not strictly comparable; the direction is.

### 5.4 Findings
1. **CONFIRMED:** In every cultured MC38 dataset checked (Zhong 2020 cells plus 7 GEO sets, all group UNKNOWN), vimentin and S100a4 are strongly expressed while the intestinal/epithelial markers (`Epcam`, `Gpa33`, `Krt8`, `Cdh17`, `Vil1`, `Krt20`, `Hnf4a`) are at or near zero. Contrast +7.5 to +16.2 log2.
2. **CONFIRMED:** Canonical fibroblast/CAF matrix genes are mostly low in cultured cells: `Col1a1` 0.02–7.8 in five of six linear-scale cultured sets (63.6 derived CPM in GSE324386, which is bimodal across its 18 WT replicates), `Fap` ≤0.1, `Acta2` ≤7.4, `Postn` ≤7.1. The mesenchymal signal in cultured MC38 is mainly `Vim`, `S100a4`, `Fn1`, and `Col3a1`.
3. **CONFIRMED (stroma control):** In Zhong 2020, the same MC38 stock shows `Col1a1` 7.8 TPM in cultured cells vs. 1322 TPM in subcutaneous tumors, `Postn` 7.1 vs. 907, `Dcn` 26 vs. 330. The rise comes from host stroma (INFERRED cause), so collagen/CAF signal in bulk in vivo tumors must not be read as tumor-intrinsic fibroblast origin.
4. **CONFIRMED:** The two 4th-tumor candidate datasets with tables (`GSE165889`, `GSE203597`), both in vivo, show strong epithelial markers (`Epcam` 9883 and 2493; `Krt8` 5979 and 26489; `Gpa33` 1011 and 4164; `Axin2` 18894 and 4388) alongside stromal markers. Their contrast is −0.96 and +1.00, clearly separated from the cultured/Zhong MC38 sets.
5. **INFERRED:** Zhong 2020 MC38 (Ribas lab) and the seven cultured GEO stocks behave like a mesenchymal, epithelial-marker-negative MC38 type, not like the 4th-tumor candidates. None of these stocks is mapped to Group A, B, or C, so this cannot be assigned to Groups A–C directly.

### 5.5 Effect on verdicts
- **Sarcoma origin for Groups A–C: still LEFT UNRESOLVED.** The check adds positive numeric evidence that several unmapped cultured MC38 stocks are vimentin-high and epithelial-marker-low, consistent with a mesenchymal state. It does not establish sarcoma lineage: EMT or mesenchymal differentiation of carcinoma cells gives the same pattern, the stocks are not tied to Groups A–C, cultured Schrörs Group A expression could not be retrieved, and there are no fibroblast or normal-colon reference controls in these tables.
- **4th tumor as original Colon 38: unchanged, PLAUSIBLE LEAD.** The independent expression numbers support its epithelial/intestinal profile, but both datasets are in vivo and neither has WGS or histology.
- **Multiple unrelated tumors under "MC38": unchanged, STRENGTHENED** by the clear expression split between the 4th-tumor candidates and the other MC38 stocks.

## Source Records
- Study 1: cell-of-origin literature check (Dec 18, 2026), summarized in Sections 1–2
- Study 2: literature and cell-bank supplier audit (Dec 18, 2026); 23-row supplier table in [`data/mc38_supplier_audit_23_studies.csv`](data/mc38_supplier_audit_23_studies.csv)
- Marker check data: GEO FTP (GSE165889, GSE203597, GSE313112, GSE195710, GSE297011, GSE297452, GSE328719, GSE324386, GSE276964, GSE244139, GSE93018); Zhong et al. 2020 Additional file 4
