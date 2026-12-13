# Lab 12 — Neural Networks (Handwritten Digit Recognition)

> **Introduction to AI and Its Application Using Python**

| Navigation | |
|---|---|
| **Repository hub** | [← Back to main README](../../README.md) |
| **Official manual** | [Lab12.pdf](Lab12.pdf) — the original assignment sheet |

---

## Overview

Lab 12 moves from single-model regression/classification to a small **neural
network** for handwritten digit recognition (binary: `0` vs `1`), as described
in the practice lab manual.

The script in this folder focuses on the core building blocks from the
exercise:

- building a 3-layer TensorFlow/Keras model
- implementing a dense layer with an explicit loop (NumPy)
- implementing a vectorized dense layer (NumPy)

It also includes quick checks that print the expected outputs shown in the lab.

## Files in This Lab

| # | File | Purpose |
|---|------|---------|
| 01 | [`task.py`](task.py) | Neural-network exercise functions + quick verification checks |
| — | [`Lab12.pdf`](Lab12.pdf) | Official lab manual |

---

## Detailed File Guide

### task.py — Neural Network Building Blocks

**Concepts demonstrated:**
- `sigmoid(z)` — activation function used by the NumPy implementations
- `build_model()` — TensorFlow/Keras `Sequential` model:
  - input shape `(400,)` (20x20 image unrolled)
  - `Dense(25, sigmoid)` → `Dense(15, sigmoid)` → `Dense(1, sigmoid)`
- `my_dense(a_in, W, b, g)` — single-example dense layer using a Python loop
- `my_sequential(x, W1, b1, W2, b2, W3, b3)` — 3-layer forward pass using
  `my_dense`
- `my_dense_v(A_in, W, b, g)` — vectorized dense layer for multiple examples
- `my_sequential_v(X, W1, b1, W2, b2, W3, b3)` — vectorized 3-layer forward pass
- `__main__` quick checks that print outputs matching the lab's expected values

**Example check output (from the script):**
```text
[0.54735762 0.57932425 0.61063923]
[[0.54735762 0.57932425 0.61063923]
 [0.57199613 0.61301418 0.65248946]
 [0.5962827  0.64565631 0.6921095 ]
 [0.62010643 0.67699586 0.72908792]]
```

---

## How to Run

```bash
cd Lab12
python3 -m pip install numpy tensorflow matplotlib
python3 task.py
```

> **Note:** The included `task.py` runs local NumPy checks in `__main__`.
> The full Coursera-style lab also uses dataset/helper files (`autils.py`,
> dataset loaders) that are not stored in this folder.

**Requirements:** Python 3.8+ recommended · `numpy`, `tensorflow` (`matplotlib` for the full notebook workflow)

---

## Manual Reference

The official lab manual for this lab: [`Lab12.pdf`](Lab12.pdf)

---

| Navigation | |
|---|---|
| **Repository hub** | [← Back to main README](../../README.md) |
