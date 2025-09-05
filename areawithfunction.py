def area_fig(x):
	if x =="cube":
		a = int(input(" enter the value of a "))
		area_cube=6*(a**2)
		volume_cube=a**3
		print(" the area of cube = ",area_cube)
		print(" the volume of cube = ",volume_cube)

	elif x =="cuboid":
		l = int(input(" enter the value of l "))
		b = int(input(" enter the value of b "))
		h = int(input(" enter the value of h "))
		area_cubiod=2*(l*b+b*h+h*l)
		volume_cubiod= l*b*h
		print(" the area of cuboid = ",area_cubiod)
		print(" the volume of cuboid = ",volume_cubiod)

	elif x=="sphere":
		r = int(input(" enter the value of r "))

		area_sphere=4*(22/7)*(r**2)
		volume_sphere=(4/3)*(22/7)*(r**3)
		print(" the area of sphere = ",area_sphere)
		print(" the volume of sphere = ",volume_sphere)

	else :
		print("invalid syntax ")

x = input(" enter the figure name -- cube, cuboid, sphere ")
"""a = int(input(" enter the value of a "))
l = int(input(" enter the value of l "))
b = int(input(" enter the value of b "))
h = int(input(" enter the value of h "))
r = int(input(" enter the value of r "))"""

area_fig(x)


