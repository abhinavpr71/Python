# class Person():
#     def __init__(self , name , age):
#         self.name = name
#         self.age = age
#     def greet(self):
#         print(f'Hello my name is {self.name}')

# p1 = Person('John' , 36)

# p1.greet()

class Student():
    def __init__(self , name , age , marks):
        self.name = name
        self.age = age
        self.marks = marks

    def introduce(self):
        print(f'Hi, my name is {self.name}. Im {self.age} years old. ')

    def have_birthday(self):
        self.age = self.age + 1
        print(f'{self.name} is now {self.age} years old.')

    def display_details(self):
        print(f'Name : {self.name} \n Age : {self.age} \n Marks : {self.marks}')

    def show_results(self):
        if self.marks >= 40:
            print(f'Result : passed')
        else:
            print(f'Result : failed ')



s1 = Student('Toby' , 16 , 30)
s2 = Student('Ken' , 18 , 50)
s3 = Student('Madara' , 17 , 90)

# s1.introduce()
# s2.introduce()

# s1.have_birthday()
# s1.introduce()

s1.display_details()
s1.show_results()

s2.display_details()
s2.show_results()

s1.display_details()
s2.show_results()