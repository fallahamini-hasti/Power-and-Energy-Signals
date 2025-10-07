# Energy and Power Signal Project (Pure Python)

This project demonstrates how to compute **energy** and **power** for discrete-time signals using only **pure Python**, without any external libraries such as NumPy or math.

## Signals Overview

### Energy Signals
1. **x1[n] = (0.8)^|n|**  
   Exponentially decaying signal.

2. **x2[n] = 1 for |n| ≤ 5, else 0**  
   Finite rectangular pulse.

### Power Signals
1. **x3[n] = cos(0.2πn)** (approximated manually)  
   Periodic cosine-like signal (approximated using discrete pattern).

2. **x4[n] = 2**  
   Constant sequence.

## Calculation Methods

The program calculates:
- **Energy:**  
  \[
  E = \sum |x[n]|^2
  \]
- **Average Power:**  
  \[
  P = \frac{1}{N} \sum |x[n]|^2
  \]

Both are computed over the discrete range **n = -50 to 50**.

## Code Structure

| Function | Description |
|-----------|--------------|
| `x1(n)` | Exponential decay |
| `x2(n)` | Rectangular pulse |
| `x3(n)` | Approximate cosine signal |
| `x4(n)` | Constant sequence |
| `energy(func)` | Computes total signal energy |
| `power(func)` | Computes average signal power |

## Example Output

