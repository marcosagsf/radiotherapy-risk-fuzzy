# Fuzzy Logic Risk Assessment for Radiotherapy (D3–D5)

Python scripts implementing **Dimensionings D3, D4, and D5** of the prospective risk assessment methodology described in:

> Martins, C. H. Q., Filho, M. A. G. S., Lima, A. M. M., Silva, A. X., & Silva, L. P. (2026).  
> *Methodology for Risk Calculation in Radiotherapy Techniques using Uncertainty Quantification through Entropy Measurement and Fuzzy Logic.*  
> Nuclear Technology (Taylor & Francis). Manuscript NT25-441251850929.

The methodology uses **Shannon entropy** to quantify barrier unavailability uncertainty and **TSK (Takagi–Sugeno–Kang) Fuzzy Logic** to aggregate those uncertainties into a final **Prospective Risk Tendency Indicator (PRTI)**.

---

## Repository structure

```
radiotherapy-risk-fuzzy/
├── D3_stage_uncertainty.py      # D3: uncertainty per functional stage
├── D4_total_uncertainty.py      # D4: total UHR and UTR
├── D5_risk_indicator.py         # D5: final PRTI
├── requirements.txt
└── examples/
    └── VMAT_prostate_cancer_case_study.txt   # complete worked example
```

---

## Requirements

- Python 3.8 or later
- [simpful](https://github.com/aresio/simpful) — TSK fuzzy inference library

Install all dependencies:

```bash
pip install setuptools==80.9.0
pip install simpful
```

---

## How to run

### Overview of the workflow

```
D2 outputs (Uefs, %)
      │
      ▼
D3_stage_uncertainty.py   ← run 6 times (FzSH, FzPH, FzTH, FzST, FzPT, FzTT)
      │  UHRs, UHRp, UHRt, UTRs, UTRp, UTRt
      ▼
D4_total_uncertainty.py   ← run 2 times (FzUHR, FzUTR)
      │  UHR (%), UTR (%)
      ▼
D5_risk_indicator.py      ← run once
      │
      ▼
    PRTI (%)
```

---

### D3 — Stage uncertainty

Run once per fuzzy system (6 runs total):

| Run | Fuzzy system | Stage       | Reliability  |
|-----|-------------|-------------|--------------|
| 1   | FzSH        | Simulation  | Human        |
| 2   | FzPH        | Planning    | Human        |
| 3   | FzTH        | Treatment   | Human        |
| 4   | FzST        | Simulation  | Technological|
| 5   | FzPT        | Planning    | Technological|
| 6   | FzTT        | Treatment   | Technological|

Each run prompts for the **three Uefs values (%)** corresponding to the FR, DB, and MSv barrier functions of that stage/reliability combination. These values come from the D2 Excel workbook.

```bash
python D3_stage_uncertainty.py
```

---

### D4 — Total uncertainty

Run twice (once for UHR, once for UTR):

```bash
python D4_total_uncertainty.py
```

Enter the three D3 outputs in the order: **Planning → Treatment → Simulation**.

---

### D5 — Prospective Risk Tendency Indicator

Run once with the two D4 outputs:

```bash
python D5_risk_indicator.py
```

---

## Fuzzy logic specification

### D3 and D4 — Membership functions

| Variable | Term | Function      | Parameters        |
|----------|------|---------------|-------------------|
| Uph, Uth, Ush | low  | Triangular   | a=0, b=0, c=80    |
| Uph, Uth, Ush | high | Trapezoidal  | a=0, b=80, c=100, d=100 |

Universe of discourse: [0, 100] for all variables.

### D3 and D4 — Consequent functions (TSK)

| Output | Function |
|--------|----------|
| PRB1 | (3·Uph + Uth + 0.5·Ush) / 4.5 |
| PRB2 | PRB1 + 1 |
| PRB3 | PRB1 + 2 |
| PRB4 | PRB1 + 3 |
| PRB5 | PRB1 + 4 |
| PRB6 | PRB1 + 5 |
| PRB7 | PRB1 + 6 |
| PRB8 | 100 (crisp) |

### D3 and D4 — Rule base (8 rules)

| Rule | Uph  | Uth  | Ush  | Output |
|------|------|------|------|--------|
| RL1  | low  | low  | low  | PRB1   |
| RL2  | low  | low  | high | PRB2   |
| RL3  | low  | high | low  | PRB3   |
| RL4  | low  | high | high | PRB4   |
| RL5  | high | low  | low  | PRB5   |
| RL6  | high | low  | high | PRB6   |
| RL7  | high | high | low  | PRB7   |
| RL8  | high OR high OR high | — | — | PRB8 |

Logical operator: AND (min T-norm) / OR (max S-norm). Inference: Sugeno weighted average.

### D5 — Membership functions

| Variable | Term     | Function   | Parameters         |
|----------|----------|------------|--------------------|
| Uch      | Uch_Low  | Triangular | a=0, b=0,   c=100  |
| Uch      | Uch_High | Triangular | a=0, b=100, c=100  |
| Ume      | Ume_Low  | Triangular | a=0, b=0,   c=100  |
| Ume      | Ume_High | Triangular | a=0, b=100, c=100  |

### D5 — Consequent functions and rules

| Rule | Uch      | Ume      | Output                      |
|------|----------|----------|-----------------------------|
| RL1  | Uch_Low  | Ume_Low  | (2·Uch + Ume) / 3           |
| RL2  | Uch_Low  | Ume_High | (2·Uch + Ume) / 3 + 5      |
| RL3  | Uch_High | Ume_Low  | (2·Uch + Ume) / 3 + 10     |
| RL4  | Uch_High | Ume_High | 100 (crisp)                 |

---

## Worked example

The `examples/` folder contains the complete VMAT prostate cancer case study (Section IV.D of the article), with all inputs and expected outputs for each script.

**Summary result:** UHR = 62.2 %, UTR = 51.5 % → **PRTI = 74.6 %**

---

## Data availability

The D1 and D2 calculations (Shannon entropy and stage effectiveness) are implemented in an Excel workbook available from the corresponding author upon request (Carlos Henrique Quintanilha Martins, carlosquintanilha@pos.id.uff.br).

---

## License

This code is provided for scientific reproducibility purposes in association with the article cited above.
