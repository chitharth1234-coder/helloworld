sales=int(input("sales exceed to amount:"))
if (sales>=100000):
    basic=4000
    hra=0.20*basic
    da=1.10*basic
    conveyance=500
    incentive=0.10*basic
    bonus=1000
    salary=basic+hra+da+conveyance+incentive+bonus
    print(f"salary is {salary}")
else: 
    basic=4000
    hra=0.10*basic
    da=1.10*basic
    conveyance=500
    incentive=0.04*basic
    bonus=500
    salary=basic+hra+da+conveyance+incentive+bonus
    print(f"saalary is {salary}")

