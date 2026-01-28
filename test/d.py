x1=int(input("enter point 1:"))
x2=int(input("enter point 2:"))
y1=int(input("enter point 3:"))
y2=int(input("enter point 4:"))
a=(x2-x1)**2
b=(y2-y1)**2
c=(a+b)**1/2
print(f"distance between two points{x1,y1} and {x2,y2} is {c}")