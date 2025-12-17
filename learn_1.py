# a = int(input("Enter val for A: "))
# b = int(input("Enter value for B: "))
# c = int(a+b)
# print("your sum is: ",c)

# ======= Even Odd =========

# a = int(input("Enter number to check EVEN or ODD"))
# if (a%2)==0:
#     print("Number is EVEN")
# else:
#     print("Number is odd")


# ======= while =========

# i=0
# while i<=4:
#     print("nim",end=" ")
#     j=0
#     while(j<=4):
#         print("Har",end=" ")
#         j+=1
#     i+=1
#     print()

# ========= for =========

# x=['nim',12,45,6,7]
# for i in x:
#     print(i)

# for i in ["nim",3,4,5]:
#     print(i)

# for i in range(0,11,2):
#     print(i)

# for i in range(30,20,-1):
#     print(i)

# ========== break ==========

# qty=10
# x = int(input("How many candy you want? : "))
# for i in range(x):
#     if x>qty:
#         print("we have 10 candy only")
#         rply = str(input("do you want? Yes/No : "))
#         if rply.lower()=="no":
#             break
#         else:
#             for j in range(qty):
#                 print(j)
#             break
#     print(i)
# print("bye")


# ========== continue =========

for i in range(1,21):
    if (i%2)==1:
        continue
    print(i)