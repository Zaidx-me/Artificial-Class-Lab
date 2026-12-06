# Lab 11 — Logistic Regression

> **Introduction to AI and Its Application Using Python**

| Navigation | |
|---|---|
| **Repository hub** | [← Back to main README](../../README.md) |
| **Official manual** | — (no PDF/manual file in this folder) |

---

## Overview

Lab 11 extends Lab 10 from predicting a number to predicting a **class**.
Instead of fitting a line for a continuous score, logistic regression learns a
decision boundary for pass/fail style classification.

This implementation uses the same student dataset and two input features:

- `Study_Hours_Per_Day`
- `Attendance_Percentage`

The target is derived from `Final_Exam_Score` using a cutoff (`pass_score = 70`
by default): scores at/above the cutoff are class `1`, otherwise class `0`.

## Files in This Lab

| # | File | Purpose |
|---|------|---------|
| 01 | [`tsk01.py`](tsk01.py) | Logistic regression with gradient descent (basic + optional regularized mode) |
| — | [`student_study_habits_ai_impact.csv`](student_study_habits_ai_impact.csv) | Dataset used for training/testing |

---

## Detailed File Guide

### tsk01.py — Logistic Regression

The script follows the same overall workflow as Lab 10 (load data, split, scale,
train, evaluate), but swaps the linear model for a sigmoid-based classifier.

**Concepts demonstrated:**
- Binary labels from a score threshold (`Final_Exam_Score >= 70`)
- Sigmoid function to convert model output into probability
- Logistic cost (cross-entropy) and gradients for `w` and `b`
- Batch gradient descent training loop
- Train/test split (every 5th valid row used as test)
- Accuracy evaluation and majority-class baseline
- Optional polynomial feature mapping + L2 regularization (`use_regularization`)
- Optional decision-boundary/cost plots (saved as PNG when plotting is enabled)
- Interactive "new data test" (single pair, multiple pairs, or a new CSV)

**Key settings inside the script:**
- `x_names = ["Study_Hours_Per_Day", "Attendance_Percentage"]`
- `score_name = "Final_Exam_Score"`
- `pass_score = 70`
- `use_regularization = False` (set `True` for the regularized version)
- `make_plots = True` (set `False` for headless runs)

---

## How to Run

```bash
cd Lab11
python3 -m pip install numpy matplotlib
python3 tsk01.py
```

> **Note:** The script expects `student_study_habits_ai_impact.csv` in the same
> folder. It may prompt for new-data testing at the end; press `0` or run
> non-interactively to skip.

**Requirements:** Python 3.6+ · `numpy` ( `matplotlib` optional for plots )

---

## Manual Reference

No manual PDF is stored in this lab folder.

---

| Navigation | |
|---|---|
| **Repository hub** | [← Back to main README](../../README.md) |
