# def greet():
#     print("hello")

# greet()

# ===== add 2 numbers ======

# def add_sub_num(num1,num2):
#     sum = num1+num2
#     sub = num1-num2
#     return sum,sub

# num1 = int(input("Enter number 1: "))
# num2 = int(input("Enter number 2: "))
# res1,res2 = add_sub_num(num1,num2)
# print(res1,res2)

# ======== position =======

# def person(name,age):
#     print(name)
#     print(age-5)

# person(25,"nim")  //gives an error as no 5 less from string
# person(age=25,name="nim")  // CORRECT

# ======= var length =======

# def sum(*b):
#     c=0
#     for i in b:
#         c+=i
#     return c    
# res = sum(1,3,4,5,6)
# print(res)

# ===== var leyword length =======

def person(name,**data):
    print(name)
    for i,j in data.items():
        print(i,":",j)
    # print(data)
person(name="nim",age=25,address="surat")