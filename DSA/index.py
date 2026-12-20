# arr = [12, 45, 7, 89, 23]

# largest = arr[0]

# for i in arr:
#     if i > largest:
#         largest = i

# print(largest)


# FIND THE SECOND LARGEST

# arr = [12, 45, 7, 89, 23]

# largest = arr[0]

# second_largest = None

# for i in arr:
#      if i > largest :
#           second_largest = largest
#           largest = i 
#      elif second_largest is None  or i > second_largest:
#         if i < largest:
#             second_largest = i

# print(second_largest)


# FIND THE SMALLEST NUMBER 

# arr = [34, 12, 67, 5, 89, 2]

# smallest = arr[0]

# for i in arr:
#     if i < smallest:
#         smallest = i

# print(smallest)


# //////////////// FIND EVEN AND ODD NUMBERS ///////////////

# arr = [12, 7, 9, 24, 36, 5, 11, 18]

# number_of_even = 0
# number_of_odd = 0

# for i in arr:
#    if i % 2 == 0 :
#       number_of_even += 1
#    else:
#        number_of_odd += 1

# print(f'Number of even : {number_of_even}')
# print(f'Number of odd : {number_of_odd}')

# /////// Challenge 5 — Calculate the sum of all elements /////

# arr = [10, 20, 30, 40, 50]

# sum = 0

# for i in arr:
#     sum += i

# print(sum)


# Challenge 6 — Reverse an array

# arr = [10, 20, 30, 40, 50]


# reversed_arr = []


# for i in range(1 , len(arr) + 1):
#     reversed_arr.append(arr[-i])
    

# print(reversed_arr)


# ////// Challenge 7 — Find duplicate elements

# arr = [1, 2, 3, 2, 4, 5, 1]
# duplicate_arr = []

# for target in arr:
#     counter = 0

#     for i in arr:
#         if i == target:
#             counter += 1
#     if counter > 1 and target not in  duplicate_arr:
#             duplicate_arr.append(target)
    
#     # print(f'{target} appears {counter} times')
# print(duplicate_arr)



arr = [1, 2, 3, 5, 6]
target = None

for i in range(arr[0] , arr[-1]+1):
    if i not in arr:
        target = i
print(target)
