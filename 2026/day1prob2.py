from collections import Counter
product = 1

file = open('input.txt').read()

contents=file.split('\n')
counted_list = Counter(contents).items()

sorted_list = sorted(counted_list, key=lambda x: x[1], reverse=True)[-3:]

for key, value in sorted_list:
    product *= int(key)

print(product)