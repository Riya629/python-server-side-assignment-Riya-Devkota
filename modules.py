# import os
# if(not os.path.exists("DATA")):
#     os.mkdir("DATA")
    
# for i in range(0,3):
#     os.mkdir(f"DATA/TUTORIAL{i+1}")

import os
folders=os.listdir("DATA")
print(folders)
for folder in folders:
    print(folder)
    print(os.listdir("DATA/"+folder))
print(os.getcwd())

