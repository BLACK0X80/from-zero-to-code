ages = {"Sara": 20, "Omar": 19}
ages["Mona"] = 21
ages["Sara"] = 21
count = len(ages)
print(ages)
print("Omar" in ages)
print(ages.get("Ali", 0))
del ages["Omar"]
print(count, len(ages))
