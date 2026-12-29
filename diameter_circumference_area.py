import math

radius = float(input("Please enter the radius of the circle\n"))
diameter = radius * 2
print("The diameter is %.2f\n" % diameter)
print("---------------------------------------")
circumference = 2 * math.pi * radius
print("The circumference is %.2f\n" % circumference)
print("---------------------------------------")
area = math.pi * radius ** 2
print("The area is %.2f\n" % area)
