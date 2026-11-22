# Lab 9 — Minimax & Alpha-Beta Pruning

> **Introduction to AI and Its Application Using Python**

| Navigation | |
|---|---|
| **Repository hub** | [← Back to main README](../../README.md) |
| **Official manual** | [Lab9.pdf](Lab9.pdf) — the original assignment sheet |

---

## Overview

Lab 9 introduces **adversarial search** for two-player games. Instead of
searching for a path to a goal state, the algorithm searches a **game tree**
where two players take turns: **MAX** tries to maximise the score and **MIN**
tries to minimise it.

Two tasks are covered:

1. **Minimax** — a recursive/backtracking algorithm that explores the full game
   tree and returns the optimal value for MAX, assuming MIN also plays
   optimally
2. **Alpha-Beta Pruning** — the same minimax decision, but with two extra
   bounds (`alpha` and `beta`) that cut off branches which cannot affect the
   final result

Both scripts represent the game tree as a small `Graph` class, so the tree is
built explicitly with nodes and edges instead of being hard-coded into the
recursion.

## Files in This Lab

| # | File | Task |
|---|------|------|
| 01 | [`Task_1.py`](Task_1.py) | Minimax on the manual's game tree — optimal value for `A` |
| 02 | [`Task_2.py`](Task_2.py) | Alpha-beta pruning on the manual's game tree — optimal value for `A` |

---

## Detailed File Guide

### Task_1.py — Minimax

Minimax evaluates a game tree bottom-up. Leaf nodes carry utility values.
Internal MAX nodes pick the child with the highest value; internal MIN nodes
pick the child with the lowest value.

**Concepts demonstrated:**
- A `Graph` class with `self.children` (node → child list) and `self.value`
  (leaf node → utility value)
- `add_node(parent, child)` — builds the tree structure
- `add_leaf(node, value)` — stores a terminal utility value
- `minimax(g, node, is_max)` — recursive search:
  - if the node has no children, return its leaf value
  - if `is_max` is `True`, return the maximum value among children
  - otherwise return the minimum value among children
- The driver builds the manual's tree (`A`..`O`) and prints the optimal value
  for the root when MAX moves first

**Example output:**
```text
Optimal value: 4
```

---

### Task_2.py — Alpha-Beta Pruning

Alpha-beta pruning returns the same optimal value as minimax, but it avoids
evaluating branches that are already too good for one player to allow.

**Concepts demonstrated:**
- The same `Graph` class used for an explicit game tree
- `alpha_beta(g, node, is_max, alpha, beta)`:
  - `alpha` = best value MAX can guarantee at this level or above
  - `beta` = best value MIN can guarantee at this level or above
- MAX updates `best` and `alpha`; MIN updates `best` and `beta`
- Pruning rule: when `beta <= alpha`, break — the remaining siblings cannot
  change the decision
- The driver builds the manual's tree and calls
  `alpha_beta(g, 'A', True, -INF, INF)`

**Example output:**
```text
Optimal value: 5
```

---

## Minimax vs Alpha-Beta (Quick Reference)

| | Minimax | Alpha-Beta |
|---|---|---|
| Result | Optimal minimax value | Same optimal minimax value |
| Extra parameters | None | `alpha`, `beta` |
| Explores whole tree? | Yes | No — prunes impossible branches |
| Why use it? | Simple baseline | Faster on large game trees |

---

## How to Run

```bash
cd Lab09
python3 Task_1.py
python3 Task_2.py
```

> **Note:** No interactive input — the game trees and leaf values are hard-coded
> in each script's driver section.

**Requirements:** Python 3.6+ · no external packages

---

## Manual Reference

The official lab manual for this lab: [`Lab9.pdf`](Lab9.pdf)

---

| Navigation | |
|---|---|
| **Repository hub** | [← Back to main README](../../README.md) |
