# Task 2: Generate and Print Simple Number Patterns
**Cognifyz — Where Data Meets Intelligence**

---

## Objective

Utilize loops to control the structure of number patterns.

---

## Steps Completed

| Step | Description | Status |
|------|-------------|--------|
| 1 | Selected number pattern types (Pyramid, Floyd's Triangle, Diamond, Pascal's Triangle, Inverted Pyramid) | ✅ |
| 2 | Developed a program to generate each selected pattern | ✅ |
| 3 | Used loops to control the structure of every pattern | ✅ |
| 4 | Verified correctness of each generated pattern | ✅ |

---

## Project Structure

```
number_patterns/
├── index.html       ← Interactive browser visualizer
├── style.css        ← Retro terminal styling
├── patterns.py      ← Python pattern generators + verification
└── README.md        ← This file
```

---

## Patterns Implemented

### 1. Number Pyramid
Each row `i` prints numbers from `1` to `i`, right-aligned with leading spaces.
```
    1
   1 2
  1 2 3
 1 2 3 4
1 2 3 4 5
```

### 2. Inverted Pyramid
Starts at row `n` and decrements to row `1`.
```
1 2 3 4 5
 1 2 3 4
  1 2 3
   1 2
    1
```

### 3. Floyd's Triangle
A right-angled triangular array of consecutive natural numbers.
```
1
2   3
4   5   6
7   8   9   10
11  12  13  14  15
```

### 4. Diamond Pattern
Ascending and descending halves using the row number as the repeated digit.
```
    1
   2 2
  3 3 3
 4 4 4 4
5 5 5 5 5
 4 4 4 4
  3 3 3
   2 2
    1
```

### 5. Pascal's Triangle
Each row is computed from the previous: `row[j] = prev[j-1] + prev[j]`.
```
     1
    1 1
   1 2 1
  1 3 3 1
 1 4 6 4 1
1 5 10 10 5 1
```

---

## How to Run

### Python Script
```bash
python patterns.py
```
Outputs all 5 patterns to the terminal and runs all verification checks.

### Browser Visualizer
Open `index.html` in any modern browser. Features:
- Select any pattern from dropdown or tabs
- Adjust size (n) from 3 to 10 via slider
- **Generate** a single pattern or **Show All** at once
- Live verification results shown below

---

## Loop Techniques Used

| Pattern | Outer Loop | Inner Loop |
|---------|-----------|-----------|
| Pyramid | `range(1, n+1)` | `range(1, i+1)` |
| Inverted | `range(n, 0, -1)` | `range(1, i+1)` |
| Floyd's | `range(1, n+1)` | `range(1, i+1)` + continuous counter |
| Diamond | Two passes: `range(1, n+1)` + `range(n-1, 0, -1)` | `range(i)` |
| Pascal's | `range(n)` | `range(1, len(row))` for row computation |

---

## Verification

The `verify_patterns()` function in `patterns.py` checks:

- **Floyd's Triangle**: Total numbers = `n × (n+1) / 2`
- **Pascal's Triangle**: Row `i` sums to `2^i`
- **Number Pyramid**: Row `i` contains exactly `i` numbers
- **Diamond**: Total rows = `2n - 1`

All checks use `assert` statements and will raise errors if any pattern is incorrect.

---

## Requirements

- Python 3.6+ (no external libraries needed)
- Any modern browser (Chrome, Firefox, Safari, Edge) for `index.html`
