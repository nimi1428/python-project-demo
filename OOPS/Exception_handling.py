#  3 types of ERROR

# 1. compile time error 
    # -> syntax error

# 2. Logical time error
    # -> wrong output

# 3. Run time Error
    # -> invalid user input


a= 5
b=2
try:
    print(a/b)
    k = int(input("enter number"))
    print(k)
except ZeroDivisionError:
    print("number can not devide by 0")
except ValueError as e:
    print("Invalid value",e)
except Exception as e:
    print("Sommethin went wrong...",e)
finally:           #finally block will executed if we get error as well -> using for close resourse we have opened
    print("bye")
