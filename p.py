print("solving quadratic eqn of type ax^2 + bx + c = 0")
a = float(input("enter value of a: "))
b = float(input("enter value of b: "))
c = float(input("enter value of c: "))
x1 = b + ((b*2 - 4*a*c)*0.5)/2*a
x2 = -b - ((b*2 - 4*a*c)*0.5)/2*a
print("x1 =",x1)
print("x2 =",x2)