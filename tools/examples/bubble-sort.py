def bubble_sort(items):
    data = list(items)
    n = len(data)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
        print("pass:", data)
    return data

numbers = [5, 2, 4, 1]
ordered = bubble_sort(numbers)
print(numbers)
print(ordered)
