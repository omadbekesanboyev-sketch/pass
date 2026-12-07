sum = int(input("Summani kiriting: "))
# a = 100 minglik kupyura
a = sum // 100000
qoldiq = sum % 100000

# b = 50 minglik kupyura
b = qoldiq // 50000
qoldiq %=50000

# c = 10 minglik kupyura
c = qoldiq // 10000
qoldiq  %= 10000

# d = 1 minglik kupyura
d = qoldiq // 1000

print(f" 100 minglik:{a} ta")
print(f" 50 minglik: {b} ta")
print(f" 10 minglik: {c} ta")
print(f" 1 minglik: {d} ta")
