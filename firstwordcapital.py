
# write a python script to capitalizes first letter of eac word in user given string.

x= input("enter the sentence :")
y=x.split()
result=""
for word in y :
	captialize_word=""
	for j in range(len(word)):
		if j==0:
			first=word[j]
			captialize_word=captialize_word+first.upper()
		else:
			captialize_word=captialize_word+word[j].lower()
	if result=="":
		result=captialize_word
	else:
		result= result+" "+captialize_word
print("original sentence ={}".format(x))
print("converted sentence = {}".format(result))


#==================================================================================================================================

###################################################without split function#########################################################

original_string = input("Enter a Sentence : ")
converted_string = ""
word = ""

for i in range(len(original_string)):
	if i == 0 or word == "" : 
		word = word + original_string[i].upper()
	elif word != "" and original_string[i] == " " :
		if converted_string == "":
			converted_string = word
		else : 
			converted_string = converted_string + " " + word
		word = ""
	else : 
		word = word + original_string[i].lower()

converted_string = converted_string + " " + word 

print("Original Sentence :{} ".format(original_string))
print("Converted Sentence :{} ".format(converted_string))

####################################################################################################################################

