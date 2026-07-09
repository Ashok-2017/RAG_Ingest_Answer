numbers = [1,2,3,4,5,6]

print(numbers.count(1))

print(numbers.index(4))


a = (1,2,3,4,5,6)

first,*middle,last=a

print(first)
print(middle)
print(last)


lst=[[1,2,3],[6,7,8],(1,"Hello",3.14,"c")]

print(lst[1][2])


nested_tuple = ((1,2,3), ("a", "b", "c"), (True, False))

for sub_tuple in nested_tuple:
    for item in sub_tuple:
        print(item, end="\n")


