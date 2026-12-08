# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 06: Functions & Libraries (Session 06)
# ============================================================
#
#  Name            : Maheen Fatima
#  GitHub username : fatimamaheeen4
#  Date            : 08 December 2026
#
#  NOTE: marks.csv must be in the SAME folder as this file
#  (needed for Task 4).
# ============================================================

import math
import csv

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# 1)  def f(x):
#         return x * 2
#     print(f(4))
#     My prediction: 8
#
# 2)  def g():
#         print("Hi")
#     r = g()
#     print(r)
#     My prediction: Hi, then None
#     (g prints "Hi" but has no return, so r is None)
#
# 3)  def h(a, b=10):
#         return a + b
#     print(h(5))
#     My prediction: 15   (b uses its default value 10)
#
# 4)  print(round(7.456, 1))
#     My prediction: 7.5
#
# 5)  import math
#     print(math.sqrt(49))
#     My prediction: 7.0   (sqrt always returns a float)
#
# 6)  for i, c in enumerate("ab"):
#         print(i, c)
#     My prediction: 0 a
#                    1 b

print("--- Exercise 1 ---")


def f(x):
    return x * 2


print(f(4))


def g():
    print("Hi")


r = g()
print(r)


def h(a, b=10):
    return a + b


print(h(5))
print(round(7.456, 1))
print(math.sqrt(49))
for i, c in enumerate("ab"):
    print(i, c)


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
print("\n--- Exercise 2 ---")


def average(nums):                  # Bug 1 (SyntaxError): the def line was missing its colon ":"
    total = sum(nums)
    avg = total / len(nums)
    return avg                      # Bug 2 (no error, prints None): the function never returned avg


result = average([72, 95])          # Bug 3 (TypeError): average takes ONE argument (a list), not two numbers
print(f"Average: {result}")

import math                         # Bug 4 (ModuleNotFoundError): the module is "math", not "maths"
print(math.sqrt(16))


# ------------------------------------------------------------
# Exercise 3: BMI calculator
# ------------------------------------------------------------
print("\n--- Exercise 3 ---")


def calc_bmi(weight, height):
    """Return BMI from weight (kg) and height (m)."""
    return weight / height ** 2


def bmi_category(bmi):
    """Return the BMI category name."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))
bmi = calc_bmi(weight, height)
print(f"BMI: {round(bmi, 2)} ({bmi_category(bmi)})")


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Three functions
# ------------------------------------------------------------
print("\n--- Task 1 ---")


def circle_area(r):
    """Return the area of a circle with radius r."""
    return math.pi * r ** 2


def is_even(n):
    """Return True if n is even, otherwise False."""
    return n % 2 == 0


def c_to_f(c):
    """Convert Celsius to Fahrenheit."""
    return c * 9 / 5 + 32


print(round(circle_area(3), 2))     # 28.27
print(is_even(7))                   # False
print(is_even(10))                  # True
print(round(c_to_f(37), 1))         # 98.6
print(round(c_to_f(0), 1))          # 32.0


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# 1)  def greet(name, greeting="Hello"):
#         return f"{greeting}, {name}!"
#     print(greet("Sara", "Salam"))
#     My prediction: Salam, Sara!
#
# 2)  def add(a, b):
#         print(a + b)
#     x = add(2, 3)
#     print(x)
#     My prediction: 5, then None
#     (add prints 5 but returns nothing, so x is None)
#
# 3)  def min_max(nums):
#         return min(nums), max(nums)
#     print(min_max([4, 9, 1]))
#     My prediction: (1, 9)   (returns a tuple)
#
# 4)  print(divmod(17, 5))
#     My prediction: (3, 2)   (quotient 3, remainder 2)
#
# 5)  print(sorted(["kiwi", "fig", "mango"], key=len))
#     My prediction: ['fig', 'kiwi', 'mango']   (sorted by length 3, 4, 5)
#
# 6)  from math import ceil
#     print(ceil(4.1))
#     My prediction: 5   (ceil rounds UP)

print("\n--- Task 2 ---")


def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


print(greet("Sara", "Salam"))


def add(a, b):
    print(a + b)


x = add(2, 3)
print(x)


def min_max(nums):
    return min(nums), max(nums)


print(min_max([4, 9, 1]))
print(divmod(17, 5))
print(sorted(["kiwi", "fig", "mango"], key=len))
from math import ceil
print(ceil(4.1))


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
print("\n--- Task 3 ---")


def get_total(nums):
    total = 0
    for n in nums:
        total += n
    return total                    # Bug 1 (returns None): "return" was outdented, outside the function


result = get_total([10, 20, 30])
print(result)                       # Bug 2 (NameError): "total" only exists inside the function; print result

with open("total.txt", "w") as f:   # Bug 3 (UnsupportedOperation): "r" is read mode; use "w" to write
    f.write(str(result))            # Bug 4 (TypeError): write() only accepts strings, so convert with str()


# ------------------------------------------------------------
# Task 4: Grade report from a CSV file
# ------------------------------------------------------------
print("\n--- Task 4 ---")


def get_grade(marks):
    """Return the grade letter for a mark."""
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


lines = []
all_marks = []

with open("marks.csv", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row["name"]
        marks = int(row["marks"])          # CSV values are strings, so convert
        lines.append(f"{name}: {marks} - {get_grade(marks)}")
        all_marks.append(marks)

for line in lines:
    print(line)

class_average = sum(all_marks) / len(all_marks)
print(f"Class average: {class_average}")

with open("report.txt", "w") as out:
    for line in lines:
        out.write(line + "\n")
    out.write(f"Class average: {class_average}\n")

# Bonus: check the average with pandas
try:
    import pandas as pd
    df = pd.read_csv("marks.csv")
    print("Pandas average:", df["marks"].mean())
except ImportError:
    print("pandas is not installed (pip install pandas openpyxl)")


# ------------------------------------------------------------
# Task 5: Your field  (Option A: GC content)
# ------------------------------------------------------------
print("\n--- Task 5 ---")


def gc_content(seq):
    """Return the percentage of G and C bases in a DNA sequence."""
    seq = seq.upper()
    if len(seq) == 0:
        return 0.0
    gc = seq.count("G") + seq.count("C")
    return round(gc / len(seq) * 100, 2)


print(gc_content("ATGCGC"))     # 66.67
print(gc_content("AATT"))       # 0.0
print(gc_content("GGCC"))       # 100.0
