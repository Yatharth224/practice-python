n=int(input("enter num :"))
r=int(input("enter num :"))
i=1
fact_n=1
while i<=n:
	fact_n=fact_n*i
	i=i+1
j=1

fact_nr=1
while j<=n-r:
	fact_nr=fact_nr*j
	j=j+1
result=fact_n/fact_nr
print(result)