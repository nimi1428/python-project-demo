# ======== init is by self constructor ===========

class person:
    def __init__(self):
        self.age = 28
        self.name = "name"
    
    def compair(self,other):
        # print("other age = ",other.age)
        # print("self age = ",self.age)

        if other.age == self.age:
            return True
        else:
            return False
        

p1 = person()
p1.age = 26
p2 = person()
if p2.compair(p1):
    print("age same")
else:
    print("age different")