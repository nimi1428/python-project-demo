# ======= linear search ==========

# - we have to search line by line using loop 

# list = [12,3,4,5,6,8,9,56]

# def search(list,n):
#     i = 0
#     while i<len(list):
#         if list[i] == n:
#             return True
#         i+=1
#     return False

# if search(list,14):
#     print("found")
# else:
#     print("not found")


# ========= binary search ===========

list = sorted([12,3,4,5,6,8,9,56])
def search(list,n):
    l=0
    u = len(list)-1
    while l<=u:
        avg = (l+u)//2
        if list[avg] == n:
            return True
        else:
            if list[avg] < n:
                l=avg+1
            else:
                u = avg-1

result = search(list,6)

if result:
    print("found")
else:
    print("not found")