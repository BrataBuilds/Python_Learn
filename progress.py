with open("Topic_Wise_Leetcode.txt","r") as file:
    text = file.read()
    
dots = 1
for i in text:
    if i==".":
        dots+=1
for i in range(1,dots):
    text = text.replace(f"{i}. ","",1)
for i in text:
    if not (i.isdigit()) and i!=",":
        text = text.replace(f"{i}","")
text = text.split(",")
questions = list(map(int,text))

import os
dirs = os.listdir("./LeetCode/Easy") + os.listdir("./LeetCode/Medium")+ os.listdir("./LeetCode/Hard")
format_py = lambda x:(int(x.replace(".py","")))
dirs = list(map(format_py,dirs))

done = 0
for i in dirs:
    if i in questions:
        done+=1
print(f"{done/len(questions)*100} %")