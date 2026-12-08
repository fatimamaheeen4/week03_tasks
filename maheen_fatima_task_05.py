# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 05: Dictionaries & Sets (Session 05)
# ============================================================
#
#  Name            : Maheen Fatima
#  GitHub username : fatimamaheeen4
#  Date            : 08 December 2026
#
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# 1)  d = {"a": 1, "b": 2}
#     print(d["b"])
#     My prediction: 2
#
# 2)  d = {"a": 1}
#     print(d.get("z", 0))
#     My prediction: 0   (key "z" is missing, so .get returns the default 0)
#
# 3)  d = {"x": 5}
#     d["x"] = 9
#     print(d)
#     My prediction: {'x': 9}
#
# 4)  print(len({"a": 1, "a": 2}))
#     My prediction: 1   (duplicate key "a"; the later value 2 replaces 1)
#
# 5)  print(len({1, 2, 2, 3}))
#     My prediction: 3   (sets remove duplicates)
#
# 6)  print(sorted({1, 2} | {2, 3}))
#     My prediction: [1, 2, 3]   (union, then sorted)

# Checking my predictions by running them:
print("--- Exercise 1 ---")
d = {"a": 1, "b": 2}
print(d["b"])                          # 2
d = {"a": 1}
print(d.get("z", 0))                   # 0
d = {"x": 5}
d["x"] = 9
print(d)                               # {'x': 9}
print(len({"a": 1, "a": 2}))           # 1
print(len({1, 2, 2, 3}))               # 3
print(sorted({1, 2} | {2, 3}))         # [1, 2, 3]


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
print("\n--- Exercise 2 ---")

marks = {"Ali": 72, "Sara": 95}
print(marks["Ali"])          # Bug 1 (KeyError): keys are case-sensitive, "ali" should be "Ali"
marks["Omar"] = 64           # Bug 2 (AttributeError): dicts have no .append(); add with marks[key] = value

for name, m in marks.items():  # Bug 3 (ValueError): looping a dict gives only keys; use .items() for (key, value)
    print(name, m)

seen = set()                 # Bug 4 (AttributeError): {} makes an empty DICT, not a set; use set()
seen.add(5)
print(seen)


# ------------------------------------------------------------
# Exercise 3: Word frequency counter
# ------------------------------------------------------------
print("\n--- Exercise 3 ---")

sentence = input("Sentence: ")
words = sentence.lower().split()

freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1

for word, count in freq.items():
    print(f"{word}: {count}")

unique_words = set(words)
print("Unique words:", len(unique_words))

# Bonus: most common word
if freq:
    most_common = max(freq, key=freq.get)
    print(f"Most common word: {most_common} ({freq[most_common]})")


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Student dictionary
# ------------------------------------------------------------
print("\n--- Task 1 ---")

students = {
    "Ali": 72,
    "Sara": 95,
    "Omar": 64,
    "Hina": 88,
    "Zain": 70,
}

students["Ayesha"] = 81        # add a 6th student
students["Omar"] = 69          # update one student's marks
del students["Zain"]           # delete one student

for name, m in students.items():
    print(name, m)

topper = max(students, key=students.get)
average = sum(students.values()) / len(students)
print(f"Topper: {topper} ({students[topper]})")
print(f"Average: {average}")


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# 1)  d = {"a": 1, "b": 2}
#     print(list(d.keys()))
#     My prediction: ['a', 'b']
#
# 2)  d = {"a": 1}
#     d["b"] = d.get("b", 0) + 1
#     print(d)
#     My prediction: {'a': 1, 'b': 1}
#     ("b" is missing, so get gives 0; 0 + 1 = 1 is stored under "b")
#
# 3)  print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})
#     My prediction: True False
#     (`in` checks KEYS only; 1 is a value, not a key)
#
# 4)  s = {3, 1, 3, 2}
#     s.add(1)
#     print(len(s))
#     My prediction: 3   (set is {1, 2, 3}; adding 1 again changes nothing)
#
# 5)  print(sorted({1, 2, 3} & {2, 3, 4}))
#     My prediction: [2, 3]   (intersection)
#
# 6)  student = {"name": "Ali", "marks": [72, 80]}
#     print(student["marks"][1])
#     My prediction: 80   (the list at "marks", index 1)

print("\n--- Task 2 ---")
d = {"a": 1, "b": 2}
print(list(d.keys()))
d = {"a": 1}
d["b"] = d.get("b", 0) + 1
print(d)
print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})
s = {3, 1, 3, 2}
s.add(1)
print(len(s))
print(sorted({1, 2, 3} & {2, 3, 4}))
student = {"name": "Ali", "marks": [72, 80]}
print(student["marks"][1])


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
print("\n--- Task 3 ---")

fruits = ["apple", "mango", "apple", "kiwi"]
count = {}
for f in fruits:
    count[f] = count.get(f, 0) + 1   # Bug 1 (KeyError): count[f] doesn't exist the first time; use .get(f, 0)

for fruit, n in count.items():       # Bug 2 (AttributeError): the method is .items(), not .item()
    print(fruit, n)

unique = set(fruits)
print(sorted(unique)[0])             # Bug 3 (TypeError): sets have no order/index, so unique[0] fails;
                                     # sort into a list first, then take index 0
print(sorted(unique))                # Bug 4 (SyntaxError): the closing ) was missing


# ------------------------------------------------------------
# Task 4: Phone book
# ------------------------------------------------------------
print("\n--- Task 4 ---")

phone_book = {}

while True:
    print("\n1) Add  2) Search  3) Delete  4) Show  5) Quit")
    choice = input("Choose: ").strip()

    if choice == "1":
        name = input("Name: ").strip()
        number = input("Number: ").strip()
        phone_book[name] = number
        print("Contact saved.")

    elif choice == "2":
        name = input("Name: ").strip()
        print(phone_book.get(name, "Not found"))

    elif choice == "3":
        name = input("Name: ").strip()
        if name in phone_book:
            del phone_book[name]
            print("Contact deleted.")
        else:
            print("Contact not found, nothing deleted.")

    elif choice == "4":
        if phone_book:
            for name, number in phone_book.items():
                print(name, ":", number)
        else:
            print("Phone book is empty.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice, please enter 1-5.")


# ------------------------------------------------------------
# Task 5: Your field  (Option A: Base counter)
# ------------------------------------------------------------
print("\n--- Task 5 ---")

dna = input("Enter a DNA sequence: ").upper().strip()

base_counts = {"A": 0, "T": 0, "G": 0, "C": 0}
invalid = set()

for base in dna:
    if base in base_counts:
        base_counts[base] += 1
    else:
        invalid.add(base)

print(base_counts)
for base, n in base_counts.items():
    print(f"{base}: {n}")

if invalid:
    print("Warning: invalid characters found:", sorted(invalid))
