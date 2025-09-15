# 1.Write a Python program to find the maximum and minimum values in a set.
nums = {10, 25, 5, 40, 15}

print("Max:", max(nums))
print("Min:", min(nums))

# 2.Write a Python program to check if a given value is present in a set or not.
nums = {10, 20, 30, 40, 50}
x = 25

if x in nums:
    print(f"{x} có trong set")
else:
    print(f"{x} không có trong set")

# 3.Write a Python program to check if two given sets have no elements in common.
set1 = {1, 2, 3, 4}
set2 = {5, 6, 7, 3}

if set1.isdisjoint(set2):
    print("Hai set không có phần tử chung")
else:
    print("Hai set có phần tử chung")

#4.Write a Python program to find all the unique words and count the frequency of occurrence from a given list of strings.
words = ["apple", "banana", "apple", "orange", "banana", "apple"]

unique_words = set(words)
print("Từ duy nhất:", unique_words)

freq = {word: words.count(word) for word in unique_words}
print("Tần suất:", freq)


#  5.Given two sets of numbers, write a Python program to find the missing numbers in the second set as compared to the first and vice versa. Use the Python set
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7}

missing_in_set2 = set1 - set2
missing_in_set1 = set2 - set1

print("Có trong set1 nhưng thiếu ở set2:", missing_in_set2)
print("Có trong set2 nhưng thiếu ở set1:", missing_in_set1)
