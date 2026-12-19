#!/usr/bin/env python3
"""MC38 fibroblast/sarcoma vs intestinal/epithelial marker expression check.
Public processed data only (GEO FTP supplementary tables / series matrices, publisher supplements via
EBI BioStudies / Springer static content). No raw reads, no alignment, no CAPTCHA bypass.
Outputs: mc38_marker_expression_long.csv, mc38_marker_expression_summary.csv, mc38_marker_expression.json
"""
import gzip, json, csv, os, statistics
import openpyxl, pandas as pd

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
OUT = os.path.dirname(os.path.abspath(__file__))
FIB = ["Col1a1","Col1a2","Col3a1","Pdgfra","Vim","Acta2","Fap","Dcn","Lum","S100a4","Postn","Fn1"]
INT = ["Epcam","Gpa33","Axin2","Vil1","Cdh17","Krt8","Krt20","Hnf4a","Lgals4"]
PANEL = {g: "fibroblast/mesenchymal" for g in FIB}
PANEL.update({g: "intestinal/epithelial" for g in INT})
GENES = FIB + INT

def gz_text(path):
    b = gzip.open(path).read()
    enc = "utf-16" if b[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8"
    return b.decode(enc, errors="replace")

def xlsx_rows(path):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb.worksheets[0]
    return [list(r) for r in ws.iter_rows(values_only=True)]

records = []   # long rows
datasets = []  # dataset metadata

def add(ds, gene, values, note=""):
    vals = [None if v is None or v == "" else float(v) for v in values]
    for i, v in enumerate(vals):
        records.append(dict(dataset=ds["id"], sample_context=ds["context"], sample_index=i + 1,
                            gene=gene, panel=PANEL[gene], unit=ds["unit"], value=v, note=note))

# ---------- 1. GSE165889 Huang 2022 (4th tumor candidate) : in vivo s.c. tumors, NTC controls ----------
ds = dict(id="GSE165889", label="Huang et al. 2022 (Kerafast/Duke)", group="4th tumor candidate (INFERRED, catalog)",
          context="in vivo subcutaneous MC38 tumors (host stroma present)", controls="NTC (non-targeting shRNA) GSM5057361-363, n=3",
          unit="GEO 'value' = abundance measurement from Cuffdiff v2.2.1; unit not stated in file (INFERRED FPKM)",
          source="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE165nnn/GSE165889/suppl/GSE165889_RAW.tar",
          status="CONFIRMED sample type and values; unit INFERRED")
tabs = []
for f in ["GSM5057361_RNA-seq_Gad1_N_1.xlsx", "GSM5057362_RNA-seq_Gad1_N_2.xlsx", "GSM5057363_RNA-seq_Gad1_N_3.xlsx"]:
    rows = xlsx_rows(os.path.join(D, f))
    tabs.append({str(r[0]): r[1] for r in rows[1:] if r[0] is not None})
for g in GENES:
    present = [g in t for t in tabs]
    add(ds, g, [t.get(g) for t in tabs], "" if all(present) else "gene absent from table" if not any(present) else "partial")
ds["genes_in_table"] = len(tabs[0]); datasets.append(ds)

# ---------- 2. GSE203597 Tomita/Niwa : in vivo s.c. tumors, WT hosts ----------
ann = {}
lines = gz_text(os.path.join(D, "GPL21163_annot.txt.gz")).splitlines()
hdr = None
for l in lines:
    if hdr is None:
        if l.startswith("ID\t"):
            hdr = l.split("\t")
        continue
    p = l.split("\t")
    if len(p) > 9:
        ann[p[3]] = p[9]
mlines = [l for l in gz_text(os.path.join(D, "GSE203597_series_matrix.txt.gz")).splitlines() if not l.startswith("!") and l.strip()]
mhdr = [h.strip('"') for h in mlines[0].split("\t")]
wt_idx = [mhdr.index(s) for s in ["GSM6176684", "GSM6176685", "GSM6176686", "GSM6176687"]]
probe_vals = {}
for l in mlines[1:]:
    p = l.split("\t")
    pid = p[0].strip('"')
    sym = ann.get(pid, "")
    if not sym:
        continue
    for s in sym.split("///"):
        s = s.strip()
        if s in PANEL:
            probe_vals.setdefault(s, []).append((pid, [float(p[i]) if p[i] not in ("", "null") else None for i in wt_idx]))
ds = dict(id="GSE203597", label="Tomita/Niwa deposit 2022 (likely Niwa et al. 2023)", group="4th tumor candidate (INFERRED, expression match only)",
          context="in vivo subcutaneous MC38 tumors in WT B6 hosts (host stroma present)", controls="MC38-WT 1-4 (GSM6176684-687), n=4",
          unit="Agilent processed signal intensity (background-subtracted, spatially detrended; not log2)",
          source="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE203nnn/GSE203597/matrix/GSE203597_series_matrix.txt.gz + GPL21163 annotation",
          status="CONFIRMED sample type and values")
probe_detail = {}
for g in GENES:
    pr = probe_vals.get(g, [])
    probe_detail[g] = [pid for pid, _ in pr]
    if not pr:
        add(ds, g, [None] * 4, "no probe annotated to gene")
        continue
    # per-sample median across probes annotated to the gene
    med = []
    for j in range(4):
        vs = [v[j] for _, v in pr if v[j] is not None]
        med.append(statistics.median(vs) if vs else None)
    add(ds, g, med, f"{len(pr)} probe(s): {','.join(pid for pid,_ in pr)}; per-sample median across probes")
ds["probe_map"] = probe_detail
datasets.append(ds)

# ---------- 3. Zhong et al. 2020 Additional file 4 (Table S3) TPM: MC38 cells in vitro AND tissue in vivo ----------
z = pd.read_excel(os.path.join(D, "papers", "zhong_MOESM4.xlsx"), sheet_name="rnaseq.tpm")
z = z.set_index("GeneSymbol")
for cols, ctx, ctl in [(["MC38.Cell", "MC38.Cell.1", "MC38.Cell.2"], "in vitro cultured MC38 cells (pure tumor cells)", "MC38.Cell x3"),
                       (["MC38.Tissue", "MC38.Tissue.1"], "in vivo subcutaneous MC38 tumors (host stroma present)", "MC38.Tissue x2")]:
    ds = dict(id="Zhong2020_" + ("cells" if "cells" in ctx else "tumors"), label="Zhong et al. 2020 BMC Genomics (MC38 from Ribas lab, UCLA)",
              group="UNKNOWN (not mapped to A/B/C/4th here)", context=ctx, controls=ctl + ", untreated",
              unit="TPM", source="https://static-content.springer.com/esm/art%3A10.1186%2Fs12864-019-6344-3/MediaObjects/12864_2019_6344_MOESM4_ESM.xlsx (sheet rnaseq.tpm)",
              status="CONFIRMED values and units")
    for g in GENES:
        if g in z.index:
            row = z.loc[g]
            if isinstance(row, pd.DataFrame):
                row = row.iloc[0]
            add(ds, g, [row[c] for c in cols])
        else:
            add(ds, g, [None] * len(cols), "gene absent from table")
    datasets.append(ds)

# ---------- 4. Cultured MC38 GEO datasets (group unknown) ----------
def table_gz(path, sep):
    rows = list(csv.reader(gz_text(path).splitlines(), delimiter=sep))
    return rows

def lookup_by_symbol(rows, sym_col, cols, header):
    idx = {h: i for i, h in enumerate(header)}
    out = {}
    for r in rows:
        if len(r) <= sym_col:
            continue
        s = r[sym_col].strip('"')
        if s in PANEL and s not in out:
            out[s] = [r[idx[c]] if idx[c] < len(r) else None for c in cols]
    return out

cultured = []
# GSE195710 FPKM
rows = table_gz(os.path.join(D, "GSE195710_Genes-FPKM-expression.txt.gz"), "\t")
h = [x.strip() for x in rows[0]]
cultured.append((dict(id="GSE195710", label="sgControl MC38 cells, PBS", group="UNKNOWN", context="in vitro cultured MC38 cells",
    controls="sgControl MC38 cells control (CC1-3), n=3", unit="FPKM",
    source="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE195nnn/GSE195710/suppl/GSE195710_Genes-FPKM-expression.txt.gz", status="CONFIRMED"),
    lookup_by_symbol(rows[1:], 1, ["CC1_fpkm", "CC2_fpkm", "CC3_fpkm"], h), 3))
# GSE297011
rows = table_gz(os.path.join(D, "GSE297011_gene_fpkm.txt.gz"), "\t")
h = rows[0]
cultured.append((dict(id="GSE297011", label="MC38 cell line, control", group="UNKNOWN", context="in vitro cultured MC38 cells",
    controls="MC38CON1-3, n=3", unit="FPKM per file name; GEO description says RPKM (label conflict recorded)",
    source="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE297nnn/GSE297011/suppl/GSE297011_gene_fpkm.txt.gz", status="CONFIRMED values"),
    lookup_by_symbol(rows[1:], h.index("gene_name"), ["MC38CON1", "MC38CON2", "MC38CON3"], h), 3))
# GSE297452
rows = table_gz(os.path.join(D, "GSE297452_1_genes_fpkm_expression_upload.txt.gz"), "\t")
h = rows[0]
cultured.append((dict(id="GSE297452", label="MC38 cells, untreated", group="UNKNOWN", context="in vitro cultured MC38 cells",
    controls="Con 1-3, n=3", unit="FPKM",
    source="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE297nnn/GSE297452/suppl/GSE297452_1_genes_fpkm_expression_upload.txt.gz", status="CONFIRMED"),
    lookup_by_symbol(rows[1:], h.index("gene_name"), ["FPKM.Con_1", "FPKM.Con_2", "FPKM.Con_3"], h), 3))
# GSE328719
rows = table_gz(os.path.join(D, "GSE328719_FPKM.MC38.WT_OE.table.txt.gz"), "\t")
h = rows[0]
wt = h[1:5]
cultured.append((dict(id="GSE328719", label="MC38 SSBP4 wild type", group="UNKNOWN", context="in vitro cultured MC38 cells (INFERRED from cell-line design)",
    controls=", ".join(wt) + ", n=4", unit="FPKM",
    source="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE328nnn/GSE328719/suppl/GSE328719_FPKM.MC38.WT_OE.table.txt.gz", status="CONFIRMED values"),
    lookup_by_symbol(rows[1:], 0, wt, h), 4))
# GSE324386 raw counts -> CPM
rows = table_gz(os.path.join(D, "GSE324386_raw_count_matrix.csv.gz"), ",")
h = rows[0]
wtc = [c for c in h if c.startswith("WT_")]
lib = {c: 0.0 for c in h[1:]}
for r in rows[1:]:
    for i, c in enumerate(h[1:], start=1):
        try:
            lib[c] += float(r[i])
        except Exception:
            pass
tab = {}
for r in rows[1:]:
    if r[0] in PANEL and r[0] not in tab:
        tab[r[0]] = [float(r[h.index(c)]) / lib[c] * 1e6 for c in wtc]
cultured.append((dict(id="GSE324386", label="MC38 wildtype/non-targeting control cells", group="UNKNOWN", context="in vitro cultured MC38 cells",
    controls=", ".join(wtc) + f", n={len(wtc)}", unit="CPM derived here from deposited raw counts (count / column total x 1e6)",
    source="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE324nnn/GSE324386/suppl/GSE324386_raw_count_matrix.csv.gz", status="CONFIRMED counts; CPM derived"),
    tab, len(wtc)))
# GSE276964 log2 normalized
xr = xlsx_rows(os.path.join(D, "GSE276964_NGS3287_normalizedLog2_invitro.xlsx"))
h = [str(x) for x in xr[0]]
wtcols = ["SAM24386166", "SAM24386167", "SAM24386168"]
tab = {}
for r in xr[1:]:
    s = str(r[1])
    if s in PANEL and s not in tab:
        tab[s] = [r[h.index(c)] for c in wtcols]
cultured.append((dict(id="GSE276964", label="MC38 M1E5 WT clones, in vitro", group="UNKNOWN", context="in vitro cultured MC38 cells",
    controls="M1E5 WT SAM24386166-168, n=3", unit="normalized log2 counts (floor about -4.82 = not detected); linear = 2^value",
    source="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE276nnn/GSE276964/suppl/GSE276964_NGS3287_normalizedLog2_invitro.xlsx", status="CONFIRMED"),
    tab, 3))
# GSE244139
rows = table_gz(os.path.join(D, "GSE244139_MC38_normalized_counts.csv.gz"), ",")
h = rows[0]
tab = {}
for r in rows[1:]:
    s = r[0].strip('"')
    if s in PANEL and s not in tab:
        tab[s] = [r[1], r[2]]
cultured.append((dict(id="GSE244139", label="MC38 WT (non-targeting Cas9)", group="UNKNOWN", context="in vitro cultured MC38 cells (INFERRED from electroporation design)",
    controls="WT_rep1-2, n=2", unit="deposited 'normalized counts' but values are negative-floored (-0.79) => log-scale (INFERRED log2)",
    source="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE244nnn/GSE244139/suppl/GSE244139_MC38_normalized_counts.csv.gz", status="CONFIRMED values; scale INFERRED"),
    tab, 2))

for ds, tab, n in cultured:
    for g in GENES:
        if g in tab:
            add(ds, g, tab[g])
        else:
            add(ds, g, [None] * n, "gene absent from table")
    datasets.append(ds)

datasets.append(dict(id="GSE313112", label="Fischl et al. 2025/2026 (NCI stock)", group="4th tumor candidate (INFERRED, catalog)",
    context="in vivo MC38 tumours (plus blood samples)", controls="Tumour, Vehicle, 120 h", unit="none: no gene-level table",
    source="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE313nnn/GSE313112/suppl/ (only strand-specific normalized bigWig tracks; RAW.tar 16 GB not downloaded)",
    status="UNKNOWN: no processed gene-level expression table deposited"))
datasets.append(dict(id="Schroers2023", label="Schrors et al. 2023 MC38-K / MC38-L", group="INFERRED Group A (catalog)",
    context="cell lines (per ENA abstract: exomes and transcriptomes of MC38 cells)", controls="n/a", unit="none retrieved",
    source="PMC supplement links returned reCAPTCHA (not bypassed); BioStudies S-EPMC10030996 mirror Files/ holds supplements of unrelated papers; PRJEB56522 has raw reads only",
    status="UNKNOWN: processed expression table not retrievable within rules"))
datasets.append(dict(id="Efremova2018", label="Efremova et al. 2018 Nat Commun", group="UNKNOWN",
    context="MC38 cell line and in vivo tumors", controls="n/a", unit="none retrieved",
    source="GSE93018 supplements are SNP-array CEL/CNA files only; series matrix has no expression table; Supplementary Data 1-4 are mutation/neoantigen lists",
    status="UNKNOWN: no processed gene-expression table found"))

# ---------- write ----------
with open(os.path.join(OUT, "mc38_marker_expression_long.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(records[0].keys()))
    w.writeheader(); w.writerows(records)

summ = []
for ds in datasets:
    if ds["id"] in ("GSE313112", "Schroers2023", "Efremova2018"):
        continue
    for g in GENES:
        vs = [r["value"] for r in records if r["dataset"] == ds["id"] and r["gene"] == g and r["value"] is not None]
        row = dict(dataset=ds["id"], context=ds["context"], unit=ds["unit"], gene=g, panel=PANEL[g], n=len(vs),
                   mean=round(statistics.mean(vs), 3) if vs else None,
                   min=round(min(vs), 3) if vs else None, max=round(max(vs), 3) if vs else None,
                   replicates=";".join(f"{v:.4g}" for v in vs))
        if ds["id"] == "GSE276964" and vs:
            row["linear_mean_2pow"] = round(statistics.mean([2 ** v for v in vs]), 3)
        summ.append(row)
keys = ["dataset","context","unit","gene","panel","n","mean","min","max","replicates","linear_mean_2pow"]
with open(os.path.join(OUT, "mc38_marker_expression_summary.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=keys)
    w.writeheader(); w.writerows(summ)
json.dump(dict(datasets=datasets, summary=summ), open(os.path.join(OUT, "mc38_marker_expression.json"), "w"), indent=1, default=str)

# print compact table
ids = [d["id"] for d in datasets if d["id"] not in ("GSE313112", "Schroers2023", "Efremova2018")]
print("gene".ljust(8) + "".join(i[:14].rjust(15) for i in ids))
for g in GENES:
    line = g.ljust(8)
    for i in ids:
        s = [x for x in summ if x["dataset"] == i and x["gene"] == g][0]
        line += ("NA" if s["mean"] is None else f"{s['mean']:.3g}").rjust(15)
    print(line)
for d in datasets:
    print(d["id"], "|", d["unit"], "|", d["context"])
print(datasets[1].get("probe_map"))


# ---------- within-sample contrast: log2( (Vim+1) / (mean(Epcam,Krt8)+1) ), computed per replicate ----------
import math
contrast = []
for ds in datasets:
    did = ds["id"]
    if did in ("GSE313112", "Schroers2023", "Efremova2018"):
        continue
    recs = [r for r in records if r["dataset"] == did]
    n = max(r["sample_index"] for r in recs)
    def v(g, i):
        for r in recs:
            if r["gene"] == g and r["sample_index"] == i:
                return r["value"]
    per = []
    for i in range(1, n + 1):
        vim = v("Vim", i)
        epi = [x for x in (v("Epcam", i), v("Krt8", i)) if x is not None]
        if vim is None or not epi:
            continue
        if did in ("GSE276964", "GSE244139"):  # deposited log2 scale: convert back to linear first
            per.append(vim - math.log2(statistics.mean([2 ** x for x in epi])))
        else:
            per.append(math.log2((vim + 1) / (statistics.mean(epi) + 1)))
    contrast.append(dict(dataset=did, context=ds["context"], n=len(per),
                         mean_log2_vim_over_epi=round(statistics.mean(per), 2),
                         min=round(min(per), 2), max=round(max(per), 2)))
with open(os.path.join(OUT, "mc38_marker_contrast.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(contrast[0].keys()))
    w.writeheader(); w.writerows(contrast)
j = json.load(open(os.path.join(OUT, "mc38_marker_expression.json")))
j["contrast_log2_vim_over_mean_epcam_krt8"] = contrast
j["contrast_note"] = "Within-sample, within-platform ratio; pseudocount +1 on linear-scale datasets; log2-scale datasets back-transformed first. Cross-platform magnitudes are not strictly comparable; direction is."
json.dump(j, open(os.path.join(OUT, "mc38_marker_expression.json"), "w"), indent=1, default=str)
for c in contrast:
    print(c)
