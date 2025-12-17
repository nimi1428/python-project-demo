from functools import reduce
# ====== it called lambda function as well =========

# - a function withoput NameError
# - no need to define function 

# f = lambda a : a*a

# result = f(10)
# print(result)

# ======== sum ========
# f = lambda a,b : a+b

# result = f(2,5)
# print(result)

# ======= filter ========

# nums = [10,2,3,4,5,6,7,8,11]
# evens = list(filter(lambda n : n%2==0,nums))
# odds = list(filter(lambda n: n%2==1, nums))
# print(evens)
# print(odds)

# ====== map =======

nums = [12,23,4,5,6,7,8,9,0,10]
evens = list(filter(lambda n:n%2==0,nums))
doubles = list(map(lambda n:n*2,evens))
reduces = reduce(lambda a,b:a+b,doubles)

print(doubles)