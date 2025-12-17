# ============ single inheritance ============

class A:
    def __init__(self):
        print("Class A Init")
    def el1(self):
        print("element 1")
    def el2(self):
        print("element 2")

class B(A):
    # if not defined then call class A's method
    # if define, it call class B's method default
    #  if want to call class A's init method, use SUPER class
    def __init__(self):
        super().__init__()
        print("class B INIT")  
    def el3(self):
        print("element 3")
    def el4(self):
        print("element 4")
    
    # we can call function also using super method
    def feat(self):
        super().el2()

r1 = B()
r1.el1()
r1.el3()
r1.feat()


# ============ multi level inheritance ==========


# class A:
#     def el1(self):
#         print("element 1")
#     def el2(self):
#         print("element 2")

# class B(A):
#     def el3(self):
#         print("element 3")
#     def el4(self):
#         print("element 4")

# class C(B):
#     def el5(self):
#         print("element 5")
#     def el6(self):
#         print("element 6")

# r1 = C()
# r1.el1()
# r1.el3()
# r1.el5()


# ============= multiple inheritance ============


class A:
    def el1(self):
        print("element 1")
    def el2(self):
        print("element 2")

class B:
    def el3(self):
        print("element 3")
    def el4(self):
        print("element 4")

class C(A,B):
    def el5(self):
        print("element 5")
    def el6(self):
        print("element 6")

r1 = C()
r1.el1()
r1.el3()
r1.el5()
