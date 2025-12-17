# ====== calling function itself is recursion =======

def rec_fect(n):
    if(n==0):
        return 1
    return n * rec_fect(n-1)

res = rec_fect(5)
print(res)