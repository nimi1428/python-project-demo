# because of multicore cpu we are running many application in same time 
# to create our own thread 

from threading import *
from time import sleep

class Hello(Thread):
    def run(self):  #default in thread class inbuilt run method so we have to write run method otherwise it will not work
        for i in range(10):
            print("hello")
            sleep(1)

class Hi(Thread):
    def run(self):
        for i in range(10):
            print("hi")
            sleep(1)


t1 = Hello()
t2 = Hi()

t1.start()
sleep(0.2)
t2.start()

# after completing t1 and t2 execution we print bye so we have to join that both

t1.join()
t2.join()
print("byee.....")