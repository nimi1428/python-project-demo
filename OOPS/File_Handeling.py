# ======= File Handeling ==========

import os
# print("CWD =", os.getcwd())
# print("Folders =", os.listdir())
# print("Full path of script =", __file__)

# ======= read file ================

# f1 = open("OOPS/generator.py", "r")

# print(f1.readline()) #1 line only print
# print(f1.read()) #read whole file
# f1.close()


# ============== write file ============

# f1 = open('test.py','w')
# f1.write("HI there ")
# f1.write("my name is nimisha")

# ========= append data ========

# f1 = open('test.py','a')
# f1.write("HI there how are you")
# f1.write("my name is nimisha")


# ======= for image =========

f1 = open("IMG_4786.HEIC","rb") #rb for read binary
f2 = open("copy.heic","wb") 
for i in f1:
    f2.write(i)
