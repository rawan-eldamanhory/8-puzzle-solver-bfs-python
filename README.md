# 8-Puzzle Solver using BFS (Python)

This project solves the classic **8-Puzzle Problem** using the **Breadth-First Search (BFS)** algorithm.

It demonstrates fundamental Artificial Intelligence concepts such as **state-space search**, **graph traversal**, and **path reconstruction**.

## 🔹 Problem Description
The 8-puzzle consists of a 3×3 grid with 8 numbered tiles and one empty space.
The goal is to transform an initial configuration into a target configuration using the minimum number of moves.

## 🔹 Algorithm Used
- Breadth-First Search (BFS)
- Queue-based traversal
- Visited state tracking to avoid cycles

## 🔹 Features
- Finds the shortest solution path
- Tracks visited states
- Prints the step-by-step solution
- Uses parent pointers for backtracking the solution path

## 🔹 Technologies
- Python
- BFS (Search Algorithm)
- Data Structures (Queue, Set)
- Deep Copy

## 🔹 How It Works
1. Start from the initial puzzle state
2. Explore all valid moves level by level
3. Store visited states to avoid repetition
4. Stop when the goal state is reached
5. Print all puzzle states from start to goal

## 🔹 How to Run
```bash
python 8-Puzzle-BFS.py
```

## 🔹 Example

Initial State:

1 2 3

5 6 0

7 8 4

Goal State:

1 2 3

5 8 6

0 7 4
