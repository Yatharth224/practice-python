#write a python script ot find and replace multiple existance of user given substrings in a universal string and universal string is also user define 

paragraph=input("write the paragraph:")
para_list=[]
y=paragraph.split()
para_list.append(y)
a=""
term=input("search the word in given paragraph:")

replace_term=input("write the replace term")

for i in para_list:
	for j in range(len(i)):
		if i[j]==term:
			#print(j)
			b=j
			b.insert(i)
			print(b)
		

			#print(i)
			#k=i[j]
			#print(k)
		#a=para_list.index(para_list[i])

		#print(a)


