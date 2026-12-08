# ==========================================
# پاسخ تمرین 1
# ==========================================
print("\n=== 1 ===\n")
numbers = [12, 5, 40, 7, 21]

print(f"Max: {max(numbers)}")
print(f"Min: {min(numbers)}")
print(f"Sum: {sum(numbers)}")

numbers.sort()

print(f"Sorted: {numbers}")


# ==========================================
# پاسخ تمرین 2
# ==========================================
print("\n=== 2 ===\n")
date = (1405, 9, 17)

year, month, day = date

print(f"Date: {year}/{month}/{day}")


# ==========================================
# پاسخ تمرین چالشی 1
# ==========================================
print("\n=== 3 ===\n")
items = []

while True:
    item = input("Item: ").lower().strip()

    if item == "done":
        break

    if item in items:
        print("Already in list")
    else:
        items.append(item)

print(f"Total items: {len(items)}")

for index, item in enumerate(items, start=1):
    print(f"{index}. {item}")
