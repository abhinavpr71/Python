# Recursion

# def countdown(n):
#     if n == 0:  #Base case
#         print('Done')
#         return

#     print(n)
#     countdown(n-1) #Recursive case

# countdown(3)


# def sum_number(n):
#     if n == 0:
#         return 0
#     return n + sum_number(n-1)
   
# print(sum_number(9))

def factorial(n):
    if n <= 1:
        return 1 
    return n * factorial(n-1)

print(factorial(5))