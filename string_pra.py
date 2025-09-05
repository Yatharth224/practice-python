'''language = 'Python'
"""first_letter = language[0]
print(first_letter) # P
second_letter = language[1]
print(second_letter) # y"""
print(len(language))
last_index = len(language) - 1

last_letter = language[last_index]
print(last_letter) # n'''

'''language = 'Python'
first_three = language[0:3] # starts at zero index and up to 3 but not include 3
print(first_three) #Pyt
last_three = language[3:5]
print(last_three) # hon
# Another way
last_three = language[-3:]
print(last_three)   # hon
last_three = language[3:]
print(last_three)   # hon

'''


'''challenge = 'i am yatharth singh chouhan'
print(challenge.count('y')) # 3
print(challenge.count('i',1)) # 1, 
print(challenge.count('th')) # 2`
'''

'''challenge = 'we are coder'
print(challenge.endswith('er '))   # True
print(challenge.endswith(' coder ')) # False'''

'''challenge = 'thirty\tdays\tof\tpython'
print(challenge)
print(challenge.expandtabs())   # 'thirty  days    of      python'
print(challenge.expandtabs(10)) # 'thirty    days      of        python'

'''

'''challenge = 'thirty days of python'
print(challenge.find('y'))  # 5
print(challenge.find('ho')) # 0'''


'''challenge = 'thirty days of python'
sub_string = 'da'
print(challenge.index(sub_string))  # 7
print(challenge.index(sub_string,1,9)) # error
'''


'''challenge = 'thirty days of pythoonnn'
print(challenge.strip('nnoth')) # 'irty days of py'''



#print(challenge.title()) # Thirty Days Of Python
challenge = 'thirty days of python'
print(challenge.swapcase())   # THIRTY DAYS OF PYTHON
challenge = 'Thirty Days Of Python'
print(challenge.swapcase())  # tHIRTY dAYS oF pYTHON