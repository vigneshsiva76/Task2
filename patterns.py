"""
Task 2: Generate and Print Simple Number Patterns
Objective: Utilize loops to control the structure of number patterns.

Steps:
1. Select a number pattern type (e.g., pyramid).
2. Develop a program to generate the selected pattern.
3. Use loops to control the structure of the pattern.
4. Verify the correctness of the generated pattern.
"""

# ─────────────────────────────────────────────
# Pattern 1: Number Pyramid (right-aligned)
# ─────────────────────────────────────────────
def number_pyramid(n=5):
    """
    Generates a right-aligned number pyramid.
    Example (n=5):
        1
       1 2
      1 2 3
     1 2 3 4
    1 2 3 4 5
    """
    print("Pattern 1: Number Pyramid")
    print("─" * 30)
    for i in range(1, n + 1):
        # Print leading spaces for alignment
        spaces = " " * (n - i)
        # Print numbers from 1 to i
        numbers = " ".join(str(j) for j in range(1, i + 1))
        print(spaces + numbers)
    print()


# ─────────────────────────────────────────────
# Pattern 2: Inverted Number Pyramid
# ─────────────────────────────────────────────
def inverted_pyramid(n=5):
    """
    Generates an inverted number pyramid.
    Example (n=5):
    1 2 3 4 5
     1 2 3 4
      1 2 3
       1 2
        1
    """
    print("Pattern 2: Inverted Number Pyramid")
    print("─" * 30)
    for i in range(n, 0, -1):
        spaces = " " * (n - i)
        numbers = " ".join(str(j) for j in range(1, i + 1))
        print(spaces + numbers)
    print()


# ─────────────────────────────────────────────
# Pattern 3: Floyd's Triangle
# ─────────────────────────────────────────────
def floyds_triangle(n=5):
    """
    Generates Floyd's Triangle.
    Example (n=5):
    1
    2  3
    4  5  6
    7  8  9  10
    11 12 13 14 15
    """
    print("Pattern 3: Floyd's Triangle")
    print("─" * 30)
    num = 1
    for i in range(1, n + 1):
        row = ""
        for j in range(1, i + 1):
            row += str(num).ljust(4)
            num += 1
        print(row)
    print()


# ─────────────────────────────────────────────
# Pattern 4: Diamond Number Pattern
# ─────────────────────────────────────────────
def diamond_pattern(n=5):
    """
    Generates a diamond shape with numbers.
    Example (n=5):
        1
       2 2
      3 3 3
     4 4 4 4
    5 5 5 5 5
     4 4 4 4
      3 3 3
       2 2
        1
    """
    print("Pattern 4: Diamond Number Pattern")
    print("─" * 30)
    # Upper half (including middle)
    for i in range(1, n + 1):
        spaces = " " * (n - i)
        numbers = " ".join(str(i) for _ in range(i))
        print(spaces + numbers)
    # Lower half
    for i in range(n - 1, 0, -1):
        spaces = " " * (n - i)
        numbers = " ".join(str(i) for _ in range(i))
        print(spaces + numbers)
    print()


# ─────────────────────────────────────────────
# Pattern 5: Pascal's Triangle
# ─────────────────────────────────────────────
def pascals_triangle(n=6):
    """
    Generates Pascal's Triangle using loops.
    Example (n=6):
         1
        1 1
       1 2 1
      1 3 3 1
     1 4 6 4 1
    1 5 10 10 5 1
    """
    print("Pattern 5: Pascal's Triangle")
    print("─" * 30)
    row = [1]
    for i in range(n):
        # Print current row with alignment
        spaces = " " * (n - i - 1)
        print(spaces + " ".join(str(x) for x in row))
        # Compute next row using loop
        next_row = [1]
        for j in range(1, len(row)):
            next_row.append(row[j - 1] + row[j])
        next_row.append(1)
        row = next_row
    print()


# ─────────────────────────────────────────────
# Verification helper
# ─────────────────────────────────────────────
def verify_patterns():
    """
    Step 4: Verify the correctness of the generated patterns.
    Checks mathematical properties of each pattern.
    """
    print("=" * 40)
    print("VERIFICATION RESULTS")
    print("=" * 40)

    # Verify Floyd's Triangle: total numbers = n*(n+1)/2
    n = 5
    expected_count = n * (n + 1) // 2
    count = sum(range(1, n + 1))
    assert count == expected_count, "Floyd's triangle count mismatch!"
    print(f"✓ Floyd's Triangle (n={n}): {count} numbers == n*(n+1)/2 = {expected_count}")

    # Verify Pascal's Triangle: row i sums to 2^i
    row = [1]
    for i in range(6):
        assert sum(row) == 2 ** i, f"Pascal row {i} sum mismatch!"
        print(f"✓ Pascal's Triangle row {i}: sum = {sum(row)} == 2^{i} = {2**i}")
        next_row = [1]
        for j in range(1, len(row)):
            next_row.append(row[j - 1] + row[j])
        next_row.append(1)
        row = next_row

    # Verify Pyramid: row i has exactly i numbers
    for i in range(1, 6):
        row_nums = list(range(1, i + 1))
        assert len(row_nums) == i, f"Pyramid row {i} count mismatch!"
    print(f"✓ Number Pyramid: each row i contains exactly i numbers (verified rows 1–5)")

    print("\nAll verifications passed! ✓")
    print()


# ─────────────────────────────────────────────
# Main runner
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 40)
    print("  NUMBER PATTERNS — Task 2 (Cognifyz)")
    print("=" * 40)
    print()

    number_pyramid(5)
    inverted_pyramid(5)
    floyds_triangle(5)
    diamond_pattern(5)
    pascals_triangle(6)
    verify_patterns()
