# ====== class var & instance var =======

class car:
    # after class it called class var 
    # it can not be change
    wheeles = 4
    def __init__(self):
        # after init is instance var 
        # it can be change 
        self.brand = "BMW" # isinstance var #
        self.mil = 10
    
c1 = car()
c2 = car()
c1.brand = "Mazda"
c2.mil = 20
c1.wheeles = 6 # it is not changes wheels to 6 bcz it is class var #

print(c1.brand, c1.mil , car.wheeles)
print(c2.brand , c2.mil, car.wheeles)