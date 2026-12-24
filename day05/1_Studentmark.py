marks = {"Amit": 78, "Priya": 92, "Raj": 85, "Neha": 88}
avg = sum(marks.values()) / len(marks)
topper = max(marks, key=marks.get)
print("Average:", avg, "| Topper:", topper)

# 2. Count characters in a string
text = "internship"
char_count = {}
for ch in text:
    char_count[ch] = char_count.get(ch, 0) + 1
print("Character counts:", char_count)

# 3. Merge two dictionaries
d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}
merged = {**d1, **d2}
print("Merged:", merged)

# 4. Invert a dictionary (swap keys and values)
inverted = {v: k for k, v in d1.items()}
print("Inverted:", inverted)