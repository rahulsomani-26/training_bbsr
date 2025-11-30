📝 Python F-String Cheat Sheet (One Page)
✅ 1. Basic Usage
name = "Rahul"
print(f"Hello {name}")

✅ 2. Number Formatting
🔹 Decimal Places
a = 3.14159
print(f"{a:.2f}")   # 3.14
print(f"{a:.3f}")   # 3.142

🔹 Padding Width
print(f"{a:8.2f}")   # '    3.14'
print(f"{a:<8.2f}")  # '3.14    '
print(f"{a:^8.2f}")  # '  3.14  '

🔹 Integer Formatting
x = 42
print(f"{x:05d}")    # 00042

✅ 3. Thousand Separators
price = 1234567.89
print(f"{price:,.2f}")   # 1,234,567.89

✅ 4. Percentage
ratio = 0.4532
print(f"{ratio:.2%}")      # 45.32%

✅ 5. Strings
text = "Python"
print(f"{text:>10}")   # right align
print(f"{text:<10}")   # left align
print(f"{text:^10}")   # center align

✅ 6. Expressions Inside f-String
print(f"{10 + 20 =}")


Output:

10 + 20 = 30

✅ 7. Dict and List Access
person = {"name": "Rahul", "age": 30}
print(f"{person['name']} is {person['age']}")

nums = [3, 4, 5]
print(f"Second number: {nums[1]}")

✅ 8. Inline Conditions (Ternary)
age = 17
print(f"{'Adult' if age >= 18 else 'Minor'}")

✅ 9. Date/Time Formatting
from datetime import datetime
now = datetime.now()
print(f"{now:%Y-%m-%d %H:%M:%S}")

✅ 10. Debugging Shortcut (Python 3.8+)
a = 10
print(f"{a=}")   # prints: a=10