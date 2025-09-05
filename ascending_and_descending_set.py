# write a python script ot sort a set in ascending order and desecnding order 


x={32,1,47,52,64}
b=list(x)
print("original number: ",b)

for i in range(len(b)):
	for j in range (i+1,len(b)):
		if b[i]>b[j]:
			b[i],b[j]=b[j],b[i]
			#temp=b[i]
			#b[i]=b[j]
			#b[j]=temp
print("ascending order : ",b)

for i in range(len(b)):
	for j in range(i+1,len(b)):
		if b[i]<b[j]:
			b[i],b[j]=b[j],b[i]
			#temp=b[i]
			#b[i]=b[j]
			#b[j]=temp
print("Descending order : ",b)


