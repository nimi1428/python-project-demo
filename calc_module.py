
def sum(a=0,b=0):
    print("1 result from sum module")
    return(a+b)

def sub(a=0,b=0):
    print("2 result from sub module")
    return(a-b)

def main():
    sum()
    sub()
if __name__ == "__main__":  
    main()
print("from demo_mod = ",__name__)
