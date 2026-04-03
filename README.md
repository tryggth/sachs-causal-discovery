# Causal Discovery Tutorial — Sachs Dataset

A hands-on educational project for learning **Causal Discovery** using the classic [Sachs et al. (2005)](https://www.science.org/doi/10.1126/science.1105809) protein signaling dataset.

## Dataset
The Sachs dataset contains flow cytometry measurements of 11 phosphoproteins and phospholipids across 14 experimental conditions (interventions included). It is the canonical benchmark for causal discovery algorithms because the ground-truth causal DAG is known from biology.

| File | Description |
|---|---|
| `Data Files/*.csv` | Per-condition protein measurements (11 variables) |
| `GroundTruth.csv` | Consensus causal graph edges from the Sachs paper |
| `sachs_description.Rmd` | Original dataset description |

## Setup

```bash
# 1. Create and activate the virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt
```

## Project Structure

```
sachs/
├── Data Files/          # 14 experimental CSV files
├── GroundTruth.csv      # Known ground truth DAG
├── requirements.txt     # Python dependencies
└── README.md
```

## Goals
- Explore and visualize the Sachs protein signaling data
- Apply causal discovery algorithms (PC, FCI, GES, LiNGAM, etc.)
- Compare discovered graphs against the ground-truth DAG
- Build intuition for when and why causal discovery works (and fails)
