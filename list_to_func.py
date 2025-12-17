# def count(list):
#     even =0
#     odd=0
#     for i in list:
#         if(i%2)==0:
#             even+=1
#         else:
#             odd+=1
#     return even,odd

# list= [12,45,6,7,8,4,5,3,5]
# even,odd = count(list)
# print("even :",even)
# print("odd :",odd)
# print(f"even: {even}, odd: {odd}")


# ====== take names from user and count len ======

# def count(name_list):
#     c=0
#     for i in name_list:
#         if len(i)>5:
#             c+=1
#     return c

# name_list=[]
# # no_of_name = 10
# for i in range(1,11):
#     name = str(input(f"ENTER Name {i} for list: "))
#     name_list.append(name)
# print(name_list)

# cnt = count(name_list)
# print("count is:",cnt)


# ======= fibonacci series =========

# def fibo(n):
#     fibo_series = []
#     a = 0
#     b=1

#     for i in range(n):
#         fibo_series.append(a)
#         a,b=b,a+b
#     return fibo_series
    
# srs = fibo(5) 
# print(srs)


# ========= factorial ==========

def fact(n):
    f = 1
    for i in range (1,n+1):
        f = f*i
    print(f)

fact(3)