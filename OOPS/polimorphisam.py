# poli morph ism -> many form 
# 1. duck typing
# 2. operator overloading 
# 3. method overloading
# 4. method overriding

# ============= Duck Typing =============

# class Dog:
#     def sound(self):
#         print("bhawww bhaww....")

# class Cat:
#     def sound(self):
#         print("mew...mew..")

# def animalsound(thing):
#         thing.sound() #dosen't need which class and object you pass, but that object should have sound method, it will call  

# D = Dog()
# C = Cat()

# animalsound(D)




# ================= operator overloading ==========

#  all operators behind the seen works as method
    
#     5 + 'abc' 
# it will give an error because there is no method built for addition of int and string

# if i say 
    
# a = 5 
# b=6 
# c=a+b #gives 11

    # behind the process it is,
     
# print(int.__add__(a,b))

# ========= it is all about overwrite inbuilt class ========= 

# class student:
#     def __init__(self,m1,m2):
#         self.m1 = m1
#         self.m2 = m2

#     def __add__(self,other):
#         m1 = self.m1 + other.m1
#         m2= self.m2 + other.m2
#         s3 = student(m1,m2)
#         print("other == ",other.m1)
#         return s3
    
#     def __gt__(self,other):
#         r1 = self.m1 + self.m2
#         r2 = other.m1 + other.m2

#         if(r1 > r2):
#             return True
#         else:
#             return False 
    
#     def __str__(self):
#         return self.m1, self.m2
        

# s1 = student(12,23)
# s2 = student(10,11)

# s3 = s1+ s2
# print(s2.__str__())

# if s1 > s2:
#     print("s1 is greater")
# else:
#     print("s2 is greater")


# ============ method overloading =============

# - if i have class with 2 method with same name and  parameter called method overloading 

# --- Example :
# if i have student class
# 2 methods: 
#         def average(a,b):
#         def average(a,b,c):

# - we can not do directly in python

# so we are doing ....

class student():
    def sum(self,a=None,b=None,c=None):
        s=0
        if(a!=None,b!=None,c!=None):
            s = a+b+c
        elif(a!=None,b!=None):
            s= a+b
        else:
            s=c
        return s

s1 = student()
r1 = s1.sum(10,2,3)
print(r1)


# ======== method overwriding =====================

# - concept same like inheritance 