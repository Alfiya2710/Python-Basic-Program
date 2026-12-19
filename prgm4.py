
# Program 1: Remove Vowels

s = "Mysore"
result = ""

for i in s:
    if i not in "aeiouAEIOU":
        result += i

print(result)


# Program 2: ASCII Sum Divisible by 4 and 5

s = "ABC"
total = 0

for i in s:
    total += ord(i)

if total % 4 == 0 and total % 5 == 0:
    print(total)
else:
    print("NA")


# Program 3: Reverse a String

s = "Bangalore"
rev = ""

for i in s:
    rev = i + rev

print(rev)


# Program 4: Check Palindrome

s = "Java"
rev = ""

for i in s:
    rev = i + rev

if s.lower() == rev.lower():
    print("palindrome")
else:
    print("not a palindrome")


# Program 5: Count Vowels and Consonants

s = "Technology"
vowels = 0
consonants = 0
vowel = "aeiou"

for i in s:
    if i.lower() in vowel:
        vowels += 1
    else:
        consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)


# Program 6: First Non-Repeating Character

s = "developer"

for i in s:
    count = 0

    for j in s:
        if i == j:
            count += 1

    if count == 1:
        print(i)
        break


# Program 7: Replace Character

s = "Karnataka"
result = ""

for i in s:
    if i == "a":
        result += "@"
    else:
        result += i

print(result)


# Program 8: Convert Uppercase and Reverse

s = "learning"
s = s.upper()
rev = ""

for i in s:
    rev = i + rev

print(rev)


# Program 9: Check Anagram

s1 = "listen"
s2 = "silent"

if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")


# Program 10: Sum of Digits in a String

s = "abc123xyz456"
total = 0

for i in s:
    if i >= '0' and i <= '9':
        total += int(i)

print(total)


# Program 11: Most Frequent Character

s = "management"
max_count = 0
result = ""

for i in s:
    count = 0

    for j in s:
        if i == j:
            count += 1

    if count > max_count or (count == max_count and i < result):
        max_count = count
        result = i

print(result)


# Program 12: Remove Duplicate Characters

s = "Mississippi"
result = ""

for i in s:
    if i not in result:
        result += i

print(result)


# Program 13: Check Unique Characters

s = "Programming"
result = True

for i in s:
    if s.count(i) > 1:
        result = False
        break

if result:
    print("All characters are unique")
else:
    print("Characters are not unique")


# Program 14: Extract Numbers and Find Their Sum

s = "hello123world456"
num = ""
total = 0

for i in s:
    if i.isdigit():
        num += i
    else:
        if num != "":
            total += int(num)
            num = ""

if num != "":
    total += int(num)

print("Numbers:", total)


# Program 15: Reverse Words in a Sentence

s = "Hello World from Java"
words = s.split()
result = ""

for i in words[::-1]:
    result += i + " "

print(result.strip())


# Program 16: Longest Substring Without Repeating Characters

s = "abcabcbb"
longest = 0

for i in range(len(s)):
    result = ""

    for j in range(i, len(s)):
        if s[j] not in result:
            result += s[j]
        else:
            break

    if len(result) > longest:
        longest = len(result)

print(longest)


# Program 17: Check Alphanumeric

s = "abcd1234"

if s.isalnum():
    print("Alphanumeric")
else:
    print("Not Alphanumeric")


# Program 18: Replace Spaces with Underscores

s = "open ai chat"
result = s.replace(" ", "_")

print(result)


# Program 19: Count Occurrence of Each Character

s = "statistics"
count = {}

for i in s:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1

print(count)


# Program 20: Toggle the Case of Each Character

s = "AbCdeF"
result = ""

for i in s:
    if i.isupper():
        result += i.lower()
    else:
        result += i.upper()

print(result)


# Program 21: Smallest and Largest Substring of Length 3

s = "welcometojava"
sub = []

for i in range(len(s) - 2):
    sub.append(s[i:i+3])

sub.sort()

print("Smallest:", sub[0])
print("Largest:", sub[-1])


# Program 22: Check Starts with Vowel and Ends with Consonant

def check(s):
    vowels = "aeiouAEIOU"

    if s[0] in vowels and s[-1] not in vowels:
        print("True")
    else:
        print("False")

check("Abcdef")


# Program 23: Separate Letters and Numbers

s = "level12345"
letters = ""
numbers = ""

for i in s:
    if i.isalpha():
        letters += i
    elif i.isdigit():
        numbers += i

print("Letters:", letters)
print("Numbers:", numbers)


# Program 24: Print All Substrings

s = "abc"

for i in range(len(s)):
    for j in range(i+1, len(s)+1):
        print(s[i:j])


# Program 25: Shift Characters by 2 ASCII Positions

s = "HelloWorld"
result = ""

for i in s:
    result += chr(ord(i) + 2)

print(result)


# Program 26: Reverse Odd Index Strings and Add

input_list = ["12345", "67890", "45678", "13579"]
output_list = []

for i in range(0, len(input_list), 2):
    a = input_list[i]
    b = input_list[i+1][::-1]

    result = str(int(a) + int(b))
    output_list.append(result[:5])

print(output_list)


# Program 27: Multiply Even Index Strings and Reverse Odd Index Strings

input_list = ["123", "456", "789", "321"]
output_list = []

for i in range(0, len(input_list), 2):
    a = str(int(input_list[i]) * 2)
    b = input_list[i+1][::-1]

    result = a + b
    output_list.append(result[-6:])

print(output_list)


# Program 28: Create a String Chain

arr = ["hello", "world", "code", "java"]
result = [arr[0]]

for i in range(1, len(arr)):
    prev = result[-1]

    if prev[-1].lower() in "aeiou":
        result.append(arr[i] + str(len(prev)))

    elif prev[-1].isdigit():
        result.append(arr[i][::-1])

    else:
        result.append(str(len(arr[i])) + arr[i])

print(result)


# Program 29: Daily Temperatures

temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
result = []

for i in range(len(temperatures)):
    count = 0

    for j in range(i+1, len(temperatures)):
        count += 1

        if temperatures[j] > temperatures[i]:
            break
    else:
        count = 0

    result.append(count)

print(result)


# Program 30: Append or Prepend String Length

input_list = ["123", "4567", "890", "12345"]
output_list = []

for i in range(len(input_list)):
    if i % 2 == 0:
        result = input_list[i] + str(len(input_list[i]))
    else:
        result = str(len(input_list[i])) + input_list[i]

    output_list.append(result[:5])

print(output_list)


# Program 31: Replace Characters at Given Indices

s = "hello"
indices = [1, 3]
replacement = "*"
result = ""

for i in range(len(s)):
    if i in indices:
        result += replacement
    else:
        result += s[i]

print(result)


# Program 32: Interleave Two Lists

arr1 = ["a", "b", "c"]
arr2 = ["1", "2", "3", "4"]
result = []

for i in range(max(len(arr1), len(arr2))):
    if i < len(arr1):
        result.append(arr1[i])

    if i < len(arr2):
        result.append(arr2[i])

print(result)
