# ========== 3 type of method ========

# 1. Instance method := used for operation on instances, it is accesor and mutetor also called as gatters and setattrs

# 2. class method := used for class argument not pass like instance, instead of self its pass class. 
#                 - it is not change for perticular function but it changes for whole class EX= if i change school name, It should affect on all students.
#                     for define have to use. 
#                       = @classmethod 
#                         def schoolname(cls):

# 3. static method:= it is not get anything not set anything just use for print static value 
#                     - define by 
#                     @staticmethod
#                     def info():
#                         print("hello, welcome students !")


# ========== Instance method ============

# class student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def set_data(self, name=None, age=None):
#         if name is not None:
#             self.name = name
#         if age is not None:
#             self.age = age

#     def get_data(self):
#         return self.name , self.age
    
# s1 = student(name="nim",age=28)
# s1.set_data(name="hardik")
# print(s1.get_data())


# ============ class method ============

class student:
    def __init__(self,name=None,age=None):
        self.name = name
        self.age = age

    @classmethod
    def schoolname(cls):
        cls.sclName = "ab ebe"
        return cls.sclName
    @staticmethod
    def greet():
        return "hello all student, Welcome to school."

s1 = student()
print(s1.schoolname())
print(s1.greet())


# =========== static method =========

# class student:
#     @staticmethod
#     def greet():
#         return "hello all student, Welcome to school."

# s1 = student()
# print(s1.greet())