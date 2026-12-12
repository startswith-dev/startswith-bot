def multiply_by_2(numbers):
    result = []
    for i in numbers:
        result.append(i * 2)
    return result

print(multiply_by_2([1, 2, 3, 4]))
print(multiply_by_2([]))
print(multiply_by_2([0, -5, 10]))