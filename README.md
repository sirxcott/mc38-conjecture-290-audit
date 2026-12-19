# MC38 Literature, Cell-Bank and Marker-Expression Audit

**Claude Conjectures #290 · MC38 cell of origin and stock heterogeneity**

- **Date:** Dec 18–19, 2026
- **Author:** Scott Privette · Sir Xcott Enterprises LLC
- **Scope:** $0, public data only. No wet-lab validation was performed, and no contact was made with Anthropic or any external laboratory.
- **Target:** [Claude Conjectures #290](https://conjectures.claude.com/genome-gazing/290)

This repository is a public literature, cell-bank and GEO/PMC marker-expression audit. It asks three questions raised by Conjectures #290: whether the label "MC38" covers more than one unrelated tumour, whether the tumours in Groups A–C are sarcomas, and whether a rare fourth tumour is the original Colon 38. It combines a cell-of-origin literature check, a 23-study supplier-to-group audit, a QA cross-check of the two, and a marker-expression check on public processed expression tables.

The full analysis is in [BRIEF.md](BRIEF.md).

## Executive verdict

| Question | Verdict | Basis |
|---|---|---|
| Does "MC38" cover multiple unrelated tumours? | **STRENGTHENED** | Independent primary papers (Schrörs 2023, Zhong 2020, Brennick 2021, Efremova 2018, Agalioti 2017, Wang 2021) corroborate deep genetic divergence across MC38 stocks. Conjectures #290 reports 665/666 non-Kras/Trp53 markers unique to one group and 1.3% germline divergence (100/7,442 sites) between Groups A and B. The expression check adds a clear split between the fourth-tumour candidates and the other MC38 stocks. |
| Are Groups A–C sarcomas? | **LEFT UNRESOLVED** | The 46–57% C>A spectrum points to a PAH/bulky-adduct carcinogen class, not a tissue. MCA-induced gliomas (CT-2A/GL261) show the same signature and mesenchymal differentiation, and Zhong 2020 attributed MC38's C>A excess to DMH. The marker check shows vimentin-high, epithelial-marker-low cultured MC38 stocks, but EMT or mesenchymal differentiation of carcinoma cells gives the same pattern, and those stocks are not mapped to Groups A–C. The "391 shared mutations with two sarcoma lines" remains `UNKNOWN`. |
| Is the rare fourth tumour the original Colon 38? | **PLAUSIBLE LEAD, THIN EVIDENCE** | It is the only group with `Apc` nonsense calls (catalog call), a 91% C>T spectrum, and strong `Epcam`/`Gpa33`/`Axin2`. It rests on 2 RNA-seq studies (`GSE165889`, `PRJNA1378553`/`GSE313112`) plus 1 expression-array-only match (`GSE203597`, `Apc` genotype unknown), with no WGS or histology. |

## Marker-expression check (public GEO/PMC tables)

Only untreated or control samples were used, and values are means across replicates. Units differ by platform (TPM, FPKM, derived CPM, array intensity, log2), so cross-platform magnitudes are not strictly comparable; the direction is.

**Cultured MC38 cells are vimentin-high and epithelial-marker-low.** In every cultured MC38 dataset checked (Zhong 2020 cells plus 7 GEO sets, all group `UNKNOWN`), `Vim` and `S100a4` are strongly expressed while the intestinal/epithelial markers (`Epcam`, `Gpa33`, `Krt8`, `Cdh17`, `Vil1`, `Krt20`, `Hnf4a`) are at or near zero. The within-sample contrast log2((Vim+1) / (mean(Epcam, Krt8)+1)) is +7.45 to +16.21 in these sets.

**Canonical fibroblast/CAF matrix genes are mostly low in cultured cells.** `Col1a1` is 0.02–7.8 in five of six linear-scale cultured sets (63.6 derived CPM in `GSE324386`), `Fap` ≤0.1, `Acta2` ≤7.4 and `Postn` ≤7.1. The mesenchymal signal in cultured MC38 is mainly `Vim`, `S100a4`, `Fn1` and `Col3a1`.

**In vitro vs. in vivo must be kept apart.** In Zhong 2020, the same MC38 stock shows `Col1a1` of **7.8 TPM in cultured cells vs. 1,322 TPM in subcutaneous tumours**, with `Postn` 7.1 vs. 907 and `Dcn` 26 vs. 330. The rise is most plausibly from host stroma (INFERRED cause), so collagen/CAF signal in bulk in vivo tumours must not be read as tumour-intrinsic fibroblast origin.

**The fourth-tumour candidate datasets stay strongly epithelial.** `GSE165889` (Huang 2022) and `GSE203597` (Tomita/Niwa), both in vivo, show strong epithelial markers (`Epcam` 9883 and 2493; `Krt8` 5979 and 26489; `Gpa33` 1011 and 4164; `Axin2` 18894 and 4388) alongside stromal markers. Their contrasts are −0.96 and +1.00, clearly separated from the cultured and Zhong MC38 sets.

| Dataset | Context | Vim | S100a4 | Col1a1 | Epcam | Krt8 | Gpa33 | Contrast (mean log2) |
|---|---|---|---|---|---|---|---|---|
| Zhong 2020 cells (TPM) | in vitro | 2045 | 1876 | 7.8 | 0.003 | 0.12 | 0.043 | 10.91 |
| Zhong 2020 tumours (TPM) | in vivo | 3008 | 698 | 1322 | 1.04 | 0.98 | 0.03 | 10.55 |
| GSE195710 (FPKM) | in vitro | 864 | 39.8 | 1.01 | 0 | 0.031 | 0 | 9.74 |
| GSE297011 (FPKM/RPKM) | in vitro | 579 | 101 | 2.0 | 0 | 0.059 | 0.022 | 9.14 |
| GSE297452 (FPKM) | in vitro | 177 | 82.3 | 0.023 | NA | 0.01 | 0.007 | 7.45 |
| GSE328719 (FPKM) | in vitro | 1262 | 615 | 0.063 | 0.85 | 3.22 | 0.33 | 8.70 |
| GSE324386 (derived CPM) | in vitro | 4047 | 77.7 | 63.6 | 0.003 | 0.043 | 0.03 | 11.92 |
| GSE276964 (2^log2) | in vitro | 2685 | 149 | 0.22 | 0.035 | 0.035 | 0.067 | 16.21 |
| GSE165889 (abundance), 4th-tumour candidate | in vivo | 4052 | NA | 3516 | 9883 | 5979 | 1011 | −0.96 |
| GSE203597 (array intensity), 4th-tumour candidate | in vivo | 29546 | 18588 | 44917 | 2493 | 26489 | 4164 | 1.00 |

`GSE244139` is on a log scale and shows the same direction (contrast 11.15). NA = gene absent from that table. Not retrievable within the rules: `GSE313112` (bigWig tracks only), Schrörs 2023 MC38-K/MC38-L (supplement links behind reCAPTCHA, not bypassed), Efremova 2018 (no processed expression table found).

**Effect on verdicts:** sarcoma origin for Groups A–C stays **LEFT UNRESOLVED**; the fourth tumour stays a **PLAUSIBLE LEAD**; multiple unrelated tumours under "MC38" stays **STRENGTHENED**.

## Supplier and cell-bank takeaways

- **Cellosaurus `CVCL_B288`** groups multiple providers under one RRID. "MC38" is a label, not a stock-level identity.
- **Kerafast is not a reliable shortcut to Group A.** The catalog maps Schrörs' Kerafast stock (MC38-K) to Group A, yet maps Kerafast-sourced Huang et al. (2022, `GSE165889`) to the fourth tumour.
- **Citation conflict:** Jiang et al. (2025, PMID 39920102) lists `ATCC CRL-2639` for MC38, which ATCC lists as `CT26.CL25`. This is a documentation discrepancy, not proof of vial contents.
- **Open gaps:** no source lab is securely matched to **Group B**; **MilliporeSigma `SCC172`** stays group-unknown; the **20 unassigned studies** lack a public run-level crosswalk.
- Schrörs MC38-K / MC38-L are labelled **INFERRED Group A (catalog-derived)**; Schrörs et al. (2023) itself never assigned A/B/C labels.

The full 23-row table is in [`data/mc38_supplier_audit_23_studies.csv`](data/mc38_supplier_audit_23_studies.csv).

## Repository map

| Path | Contents |
|---|---|
| [`README.md`](README.md) | This overview |
| [`BRIEF.md`](BRIEF.md) | Full combined QA and synthesis brief, including verdicts, cross-checks, marker tables and next steps |
| [`scripts/mc38_marker_expression.py`](scripts/mc38_marker_expression.py) | Extraction script for the marker-expression check |
| [`data/mc38_marker_expression_summary.csv`](data/mc38_marker_expression_summary.csv) | Per-dataset, per-gene mean, min, max and replicate values |
| [`data/mc38_marker_contrast.csv`](data/mc38_marker_contrast.csv) | Within-sample vimentin vs. epithelial contrast per dataset |
| [`data/mc38_marker_expression_long.csv`](data/mc38_marker_expression_long.csv) | One row per dataset, sample and gene |
| [`data/mc38_supplier_audit_23_studies.csv`](data/mc38_supplier_audit_23_studies.csv) | 23-study supplier-to-tumour-group audit with source URLs |
| [`CITATION.cff`](CITATION.cff) | Citation metadata |
| [`LICENSE`](LICENSE) | CC BY 4.0 |

Raw downloads (GEO supplementary files, series matrices, publisher supplements) are not redistributed here; they remain available from their public sources listed inside the script.

## Reproducing the marker check

The script reads public processed inputs from a `data/` folder **beside the script** and writes its outputs beside the script. Expected inputs, as recorded in the script's source URLs:

```
scripts/
  mc38_marker_expression.py
  data/
    GSM5057361_RNA-seq_Gad1_N_1.xlsx ... GSM5057363_RNA-seq_Gad1_N_3.xlsx   (GSE165889_RAW.tar)
    GPL21163_annot.txt.gz, GSE203597_series_matrix.txt.gz
    papers/zhong_MOESM4.xlsx                                               (Zhong 2020 Additional file 4)
    GSE195710_Genes-FPKM-expression.txt.gz
    GSE297011_gene_fpkm.txt.gz
    GSE297452_1_genes_fpkm_expression_upload.txt.gz
    GSE328719_FPKM.MC38.WT_OE.table.txt.gz
    GSE324386_raw_count_matrix.csv.gz
    GSE276964_NGS3287_normalizedLog2_invitro.xlsx
    GSE244139_MC38_normalized_counts.csv.gz
```

```bash
pip install openpyxl pandas
cd scripts
python3 mc38_marker_expression.py
```

Compare the regenerated `mc38_marker_expression_summary.csv`, `mc38_marker_contrast.csv` and `mc38_marker_expression_long.csv` with the copies in [`data/`](data/).

## Wet-lab validation checklist

For an eligible academic or nonprofit laboratory partner:

1. Obtain authenticated vials representing Groups A, B, C and the fourth tumour.
2. STR profiling and whole-genome sequencing of each vial.
3. Immunohistochemistry: pan-cytokeratin / EPCAM / CDH17 versus vimentin / SMA / desmin.
4. Same-batch RNA-seq against fibroblast and intestinal panels, with bona-fide MCA sarcoma and normal colon controls.
5. Identify and re-sequence the two unnamed "sarcoma" lines behind the 391-mutation claim.

Best computational step if WGS is available: the Polak et al. (2015) chromatin-accessibility test, correlating per-group 1 Mb mutation density against mouse ENCODE intestinal epithelium versus connective-tissue/fibroblast epigenomes, controlling for the PAH signature.

## Evidence labels and methodology

- **CONFIRMED:** verified from the primary record (paper, vendor record or deposited table). It does not verify a physical vial or an unknown group.
- **INFERRED:** a group assignment or sample-to-paper match that depends on a cross-source comparison, such as a catalog reading.
- **UNKNOWN:** a material identity conflict, or evidence that is missing or could not be retrieved.

Catalog group assignments from Conjectures #290 are treated as catalog claims, not independent confirmations. "Not reported" does not mean wild type.

**AI-assisted research.** This audit was prepared with AI assistance: AI tools were used to gather and read public literature, GEO/BioProject records and cell-bank entries, to cross-check the two source studies, and to write and run the extraction script on public processed expression tables. Every reported number in this repository was checked against the generated CSV outputs. No raw sequencing reads were reanalysed, no CAPTCHA was bypassed, and no wet-lab work was done. The conclusions are evidence assessments, not experimental proof.

## License

Text, tables and data in this repository are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Please cite using [`CITATION.cff`](CITATION.cff). Underlying third-party datasets remain subject to their original sources' terms.
