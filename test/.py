a=int(input("enter a number:"))
b=int(input("enter a number:"))
c=(a:=b)
d=a
e=(b:=d)
print(f"a is {c}")
print(f"b is {e}")