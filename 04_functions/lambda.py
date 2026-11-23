# //////////// lambda //////////////////

# lambda function is samll annonymous function.It can take multiple arguments but it contains only one expression.

# square = lambda x : x ** 2

# print(square(8))


#Q2 . create a lambda function that accepts two numbers and returns the larger number

# largest = lambda x , y : max(x,y)

# print(largest(90,15))

#Q3 . create a lambda that accepts one number and return twice its value

# twice = lambda x : x * 2 

# result = twice(9)
# print(result)

# Q4 . create a lambda that returns "Even" if a number is even. otherwise "odd"

# even_or_odd = lambda number : "EVEN" if number % 2 == 0 else "ODD"

# print(even_or_odd(9))

# Q5. create a lambda that accepts two numbers and returns the smaller one.

# smaller = lambda x , y : min(x,y)

# print(smaller(10,7)) 

# Q4 create a lambda function that calculate total price

# total_price = lambda price , quantity : price * quantity

# product1 = total_price(250,4)
# print(product1)

# Q5. use lambda with sorted() to sort thelist of dictionaries by age , from youngest to oldest.

people = [
    {'name': 'alex' , 'age': 25,},
    {'name': 'sam' , 'age': 19,},
    {'name': 'john' , 'age': 32,},
    {'name': 'david' , 'age': 22,}
]

# for person in people:
#     print(person['name'], person['age']) ***********Dictionary iteration inside a loop iteration.
    
sort_by_age = sorted(people , key=lambda person: person['age'])

print(sort_by_age)