import os 
# 查看当前目录下有什么
for f in os.listdir('.'): 
        print(f)     
        if os.path.isfile(f):  
            print(f)
            print(1)
            os.remove(f)