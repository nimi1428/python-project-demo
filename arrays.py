from array import *

# val = array('i',[12,345,-56,87,6,3])
# print(val.buffer_info())
# val.append('45')
# val.reverse()
# print(val.__len__())
# print(val[2])

# new_arr = array(val.typecode, (v for v in val))

# new_sqr_arr = array(val.typecode, (a*a for a in val))

# print(new_sqr_arr)


# ======== input from user =======

arr = array('i',[])

x = int(input("enter the length of the array: "))

for i in range(x):
    val = int(input("Enter the val : "))
    arr.append(val)
print(arr)

# ======== fmanuel ind index from array =======

inp = int(input("Enter value for search"))
k = 0
for i in arr:
    if i==inp:
        print(k)
        break
    k+=1

# ======= search by function ========

print(arr.index(inp))