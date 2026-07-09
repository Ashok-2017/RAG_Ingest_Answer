numbers=[1,1,2,2,3,3,4,4,5,5]

frequency={}

for number in numbers:
    if number in frequency:
        frequency[number]+=2
    else:
        frequency[number]=1

print(frequency)


def print_details(*args):
    for value in args:
        print(value)


print_details(1,3,4,5,6,"rohila")

def details(*args,**kwargs):
    for key,value in kwargs.items():
        print(f"{key}: {value}")


details(1,3,4,5,6,"rohila", name="vikram", age="5")


def multiply(a,b):
    return a*b, b

print(multiply(10,5))
