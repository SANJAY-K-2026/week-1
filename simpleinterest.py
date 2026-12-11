P = float(input("enter principle amount = "))
R = float(input("enter rate of interest = "))
T = float(input("enter the time(in years) = "))
SI = (P*R*T)/100
amount = P+SI
print("simple interest = ",SI)
print("Total amount = ",amount)
