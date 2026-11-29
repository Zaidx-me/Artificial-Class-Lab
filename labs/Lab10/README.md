# Lab 10 — Linear Regression

> **Introduction to AI and Its Application Using Python**

| Navigation | |
|---|---|
| **Repository hub** | [← Back to main README](../../README.md) |
| **Official manual** | [Lab 10.pdf](Lab%2010.pdf) — the original assignment sheet |

---

## Overview

Lab 10 implements **linear regression with one variable**. The goal is to learn
a line `f(x) = w*x + b` that predicts a numeric output from one input by
minimising mean squared error with **batch gradient descent**.

The lab uses the `student_study_habits_ai_impact.csv` dataset. The scripts read
numeric columns from the CSV, split the data into train/test rows, scale values
using the training set, train `w` and `b`, and then report predictions/accuracy.

Two scripts are included:

1. **LR_lab10_original.py** — the original lab-style implementation
2. **LR.py** — a cleaned version with the same learning flow and clearer
   structure/comments

## Files in This Lab

| # | File | Purpose |
|---|------|---------|
| 01 | [`LR_lab10_original.py`](LR_lab10_original.py) | Original linear regression script (CSV-driven, single feature) |
| 02 | [`LR.py`](LR.py) | Cleaned linear regression script with the same core algorithm |
| — | [`student_study_habits_ai_impact.csv`](student_study_habits_ai_impact.csv) | Dataset used by the scripts |
| — | [`requirements.txt`](requirements.txt) | Python packages used for plotting/numeric helpers |

---

## Detailed File Guide

### LR_lab10_original.py — Original Lab Script

This is the straightforward lab implementation. It reads the CSV, picks numeric
columns, trains a one-feature linear model, and prints training progress.

**Concepts demonstrated:**
- Reading CSV data with Python's `csv` module
- Selecting numeric input/output columns (`x`, `y`)
- Train/test split (every 5th row used for testing)
- Feature/target scaling using training-set maxima
- Cost function (mean squared error form used in the lab)
- Gradient computation for `w` and `b`
- Batch gradient descent updates
- Prediction on new input values

### LR.py — Cleaned Version

`LR.py` keeps the same algorithm but organises it into small functions and adds
safer checks (missing columns, empty/invalid data, zero scaling values).

**Concepts demonstrated:**
- Same linear model: `f(x) = w*x + b`
- `compute_cost(...)` and `compute_gradient(...)` as explicit functions
- `gradient_descent(...)` training loop
- Train/test evaluation and sample predictions
- Optional plotting support (`matplotlib`) when available

---

## How to Run

```bash
cd Lab10
python3 -m pip install -r requirements.txt
python3 LR_lab10_original.py
# or
python3 LR.py
```

> **Note:** The scripts read `student_study_habits_ai_impact.csv` from the same
> folder. Some runs may prompt for new input values depending on the script path.

**Requirements:** Python 3.6+ · `numpy`, `matplotlib` (see `requirements.txt`)

---

## Manual Reference

The official lab manual for this lab: [`Lab 10.pdf`](Lab%2010.pdf)

---

| Navigation | |
|---|---|
| **Repository hub** | [← Back to main README](../../README.md) |
