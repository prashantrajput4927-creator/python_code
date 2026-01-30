import os
a=input("Enter Loc:")
b=input("Enter Folder Name:")
c=input("Enter File Name:")

f=a+b
os.mkdir(f)

fi=f+'/'+c
d=open(fi,"w")

x=input("Enter Data:")
d.write(x)