def date():
	x=(input("enter the date in dd/mm/yy formate:"))
	s=x.split("/")
	a=int(s[0])
	
	return a

def month():
	
	x=(input("enter the date in dd/mm/yy formate:"))
	s=x.split("/")
	b=int(s[1])
	
	return b

def year():
	x=(input("enter the date in dd/mm/yy formate:"))
	s=x.split("/")
	c=int(s[2])
	
	return c


def age_cal(age):
	d=2025-age
	print(" your age will be .{}".format(d))

def main():
	a=date()
	b=month()
	c=year()
	age_cal(c)

if __name__ == '__main__':
	main()


