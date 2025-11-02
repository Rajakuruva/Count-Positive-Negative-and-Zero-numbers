#  Problem 7 — Count Positive, Negative, and Zero Elements in an Array

---

##  Problem Statement
Write a Python function to count the total number of **positive**, **negative**, and **zero** elements in a given array (list).  

If the array is empty, return `(0, 0, 0)`.

---

##  Approach
1. Initialize three counters:  
   - `p_count` for positive numbers  
   - `n_count` for negative numbers  
   - `z_count` for zeros
2. Traverse each element in the array:
   - If the number is positive, increment `p_count`.
   - If the number is negative, increment `n_count`.
   - If the number is zero, increment `z_count`.
3. Return the counters as a tuple `(p_count, n_count, z_count)`.

---

##  Time & Space Complexity
- **Time Complexity:** O(n) — each element is visited once.  
- **Space Complexity:** O(1) — only three counters are used.

---

##  Code
```python
def count_positive_negative_and_zero_values(array):
    if len(array) == 0:
        return 0, 0, 0
    
    p_count = 0
    n_count = 0
    z_count = 0
    
    for num in array:
        if num < 0:
            n_count += 1
        elif num > 0:
            p_count += 1
        else:
            z_count += 1
    return p_count, n_count, z_count
```
---

## Test Cases

| Input | Output |
|--------|--------|
| `[1, 2, 3, 4, 5, 6]` | `Positive: 6, Negative: 0, Zero: 0` |
| `[]` | `Positive: 0, Negative: 0, Zero: 0` |
| `[-1, -2, -3, -4, -5, -6]` | `Positive: 0, Negative: 6, Zero: 0` |
| `[-1, 2, -3, -4, 5, 6]` | `Positive: 3, Negative: 3, Zero: 0` |
| `[0, 0, 0, 0]` | `Positive: 0, Negative: 0, Zero: 4` |
| `[0, -1, 2, 3, 0, -4, 6]` | `Positive: 3, Negative: 2, Zero: 2` |

---

## Output Example

---
Case1: Positive: 6, Negative: 0, Zero: 0
Case2: Positive: 0, Negative: 0, Zero: 0
Case3: Positive: 0, Negative: 6, Zero: 0
Case4: Positive: 3, Negative: 3, Zero: 0
Case5: Positive: 0, Negative: 0, Zero: 4
Case6: Positive: 3, Negative: 2, Zero: 2

---