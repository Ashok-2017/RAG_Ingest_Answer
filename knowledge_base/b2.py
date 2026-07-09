set2 = {1,2,3,4,5,6}

set1 = {3,4,5,6}

my_set = set1.difference(set2)

print(my_set)

my2 = set1.issubset(set2)

print(my2)

my3 = set1.issuperset(set2)

print(my3)

text = "I would like to become an AI architect"

words = text.split()

unique_words = set(words)

print(unique_words)


print(len(unique_words))
