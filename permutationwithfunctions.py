def fact(x):
	result=1
	for i in range (1,x+1):
		result=result*i

	return result

n= int (input("enter the number of items:"))
r= int(input("enter the number of choosen items:"))


d=fact(n)
e=fact(n-r)
f=(d/e)
print("the permutation of npr is",f)


'''git push 
git status
git diff
git add
git commit
git push origin file name


git pull
git pull origin file name '''