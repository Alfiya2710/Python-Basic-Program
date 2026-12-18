
# 1. Remove duplicates from a list

a = [10, 20, 30, 40, 20, 10]
b = []

for i in a:
    if i not in b:
        b.append(i)

print("1. Remove duplicates:", b)


# 2. Count unique words in a string

a = "apple banana apple orange mango"
b = []

for i in a.split():
    if i not in b:
        b.append(i)

print("2. Unique words:", b)
print("Unique word count:", len(b))


# 3. Find common elements in two sets

a = {10, 20, 30, 40}
b = {20, 30, 60, 70}
c = []

for i in a:
    if i in b:
        c.append(i)

print("3. Common elements:", c)


# 4. Find vowels in a string and count them

a = "hellokitty"
vowels = "aeiou"
b = []

for i in a:
    if i in vowels:
        b.append(i)

print("4. Vowels:", b)
print("Count vowels:", len(b))


# 5. Check whether all characters are unique

a = "python"
b = []
unique = True

for i in a:
    if i in b:
        unique = False
        break
    else:
        b.append(i)

if unique:
    print("5. All characters are unique")
else:
    print("5. Characters are not unique")


# 6. Find the missing number

a = [1, 2, 4, 5, 6]
n = 6
total = 0

for i in range(1, n + 1):
    total = total + i

for i in a:
    total = total - i

print("6. Missing number:", total)


# 7. Find the first repeating element

a = [10, 20, 30, 20, 40]
b = []

for i in a:
    if i in b:
        print("7. First repeating element:", i)
        break
    else:
        b.append(i)


# 8. Check whether a string is a pangram

a = "the quick brown fox jumps over the lazy dog"
b = "abcdefghijklmnopqrstuvwxyz"
count = 0

for i in b:
    if i in a:
        count = count + 1

if count == 26:
    print("8. Pangram")
else:
    print("8. Not pangram")


# 9. Perform set operations

setA = {10, 20, 30, 40}
setB = {30, 40, 50, 60}

setA.add(70)
print("9. After adding:", setA)

print("Number of elements:", len(setA))

setA.remove(20)
print("After removing 20:", setA)

try:
    setA.remove(100)
except KeyError:
    print("100 is not present in setA")

setA.discard(100)
print("After discard:", setA)

backup = setA.copy()
print("Backup:", backup)

setA.pop()
print("After pop:", setA)

print("Union:", setA.union(setB))
print("Intersection:", setA.intersection(setB))
print("Difference:", setA.difference(setB))
print("Symmetric Difference:", setA.symmetric_difference(setB))

print("Subset:", setA.issubset(setB))
print("Superset:", setA.issuperset(setB))
