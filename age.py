"""def day():
	a= int (input(" enter your birth date :"))
	return a
def month():
	b= int(input(" enter your month :"))
	return b
def year():
	c=int(input(" enter your year :"))
	return c

def age_cal(age):
	d=2025-age
	print(" your age will be .{}".format(d))


def main():
	a=day()
	b=month()
	c=year()
	age_cal(c)

if __name__ == '__main__':
	main()"""

def day():
	a= int (input(" enter your birth date :"))
	return a
def month():
	b= int(input(" enter your Birth month :"))
	return b
def year():
	c=int(input(" enter your Birth year :"))
	return c
def current_month():
	x=int(input(" enter the todays  date   :"))
	y=int(input(" enter the running month  :"))
	z=int(input (" enter the current year"))

	return (x,y,z)


def age_cal(a, b, c, y, x, z):
	if x < a:
		x += 30
		y -= 1

	if y < b:
		y += 12
		z -= 1

	day = x - a
	month = y - b
	year = z - c

		

	print(" your age will be .{} years and {} months and {} days".format(year, month,day))

print("welcome to age calculator ")

def main():
	a=day()
	b=month()
	c=year()
	print("enter the current year details")		
	x,y,z=current_month()
	age_cal(a, b, c, y, x, z)
	

	
if __name__ == '__main__':
	main()


