import sys
import gc

# 1. Dynamic Typing
x = 42
print(x, type(x))

x = "Hello"
print(x, type(x))


# 2. Same Object
a = [1, 2, 3]
b = a

b.append(4)

print(a)
print(a is b)


# 3. Difference between == and is
c = [1, 2, 3, 4]

print(a == c)
print(a is c)


# 4. Immutable Object
n = 10
print(id(n))

n += 1
print(id(n))


# 5. Mutable Object
nums = [1, 2, 3]
print(id(nums))

nums += [11]
print(id(nums))


# 6. Reference Counting
data = [10, 20, 30]

print(sys.getrefcount(data))

data2 = data

print(sys.getrefcount(data))



# 7. Garbage Collection
list1 = []
list2 = []

list1.append(list2)
list2.append(list1)

del list1
del list2

print("Objects collected:", gc.collect())