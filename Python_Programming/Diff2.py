"""
What is the difference between:
a = 10
b = 10
and
a = [10]
b = [10]
Explain using id()."""
a = 10
b = 10
# it show address of a and b    where store  those element are in form of integer

a = [10]
b = [10]

# it show address of a and b where store  those element are in form of list

print(id(a))
print(id(b))
