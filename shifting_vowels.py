
# Shift Vowels → Replace every vowel with the next vowel in the sequence (a→e, e→i, i→o, o→u, u→a). Preserve case sensitivity.

var_a= input("Enter the string :")
shifted_string=""




for i in range(len(var_a)):
    char = var_a[i]
    if char =='a':
    	shifted_string +='e'
    
    elif char == 'e':
    	shifted_string +='i'

    
    elif char =='i':
    	shifted_string +='o'
    
    elif char =='o':
    	shifted_string +='u'
   
    elif char =='u':
    	shifted_string +='a'
 

    else:
        shifted_string += char



print("Shifted Vowels:", shifted_string)

















'''a =[]
a.append(var_a)
print(a)
for i in range(len(a)):
	for j in range(i+1,len(a)):




tell'''