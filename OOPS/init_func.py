class computer:
    def __init__(self,cpu,ram):
        self.cpu = cpu
        self.ram = ram
        
    def config(self):
        print(f"cpu :{self.cpu} , ram:{self.ram}")

conf1 = computer("I5",28)
conf1.config()
