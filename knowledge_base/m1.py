def generate_numbers(n):
    for i in range(n):
        yield i


for num in generate_numbers(1000):
    print(num)
    if num > 0:
        break
