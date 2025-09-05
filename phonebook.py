"""def create_contact():
	name=input("enter your name :")
	email=input("enter your email:")
	phone_no=input("enter your phone number:")
	contact_list=[name,email,phone_no]
	master_list.append(	contact_list)
	print("contact added succesfully ")
	print(master_list)
	display_contact(contact_list)


def display_contact(x):
	print("=====================")
	print("Name :",x[0])
	print("Email :",x[1])
	print("Phone Number :",x[2])
	print("=====================")

def search_contact():
	search=input("enter your name :")
	for i in master_list:
		if i[0]==search:
			print("name",i[0])
			print("Email",i[1])
			print("number",i[2])



def display_all_contact():
	for i in master_list:
		display_contact(i)

def update_contact():
    name = input("Enter the name you want to update: ")
    for i in master_list:
        if i[0] == name:
            print("Contact found. What do you want to update?")
            print("1. Name\n2. Email\n3. Phone Number")
            choice = input("Enter your choice: ")

            if choice == "1":
                new_name = input("Enter new name: ")
                i[0] = new_name
            elif choice == "2":
                new_email = input("Enter new email: ")
                i[1] = new_email
            elif choice == "3":
                new_phone = input("Enter new phone number: ")
                i[2] = new_phone
            else:
                print("Invalid option")

            print("Contact updated successfully!")
            display_contact(i) 
            break
    else:
        print("Contact not found!")

def delete_contact():
	delete=input("enter your name :")
	for i in master_list:
		if delete==i[0]:
			master_list.remove(i)
			print("Contact deleted succesfully ")
			display_all_contact()
		
	


master_list = [["yatharth","yatharthchouhan22@gmail.com","9584902899"],["Sunny","sunny@gmail.com","09876783434"],["bhavesh","bhavesh@gmail.com","7803068294"]] #global variable
continue_check = True
while continue_check:

	print("welcome to phone book")
	opt_choice=input(" press 1 for create contact in phone book:\n press 2 for display contacts:\n press 3 for search contacts: \n press 4 for  update contacts:\n press 5 for delete contact: \n enter the valid choice: ")
	if opt_choice=="1":
		create_contact()
	elif opt_choice=="2":
		display_all_contact()
	elif opt_choice=="3":
		search_contact()
	elif opt_choice=="4":
		update_contact()
	elif opt_choice=="5":
		delete_contact()
	else :
		print("invalid synatx ")

	choice = input("Enter Y to continue and N to stop: ")
	if choice == "n" or choice=="N":
        	continue_check = False
        	print("Thanks for using our program")"""






###########################################################################################################################################


##############################################################MORE Optimized code of phone boook##########################################











def create_contact():
	name = input("Enter Contact Name : ")
	email = input("Enter Contact Email : ")
	phone_number = input("Enter Contact Phone Number : ")
	contact_entry = [name,email,phone_number]
	master_list.append(contact_entry)
	print("Contact Added Successfully")
	print(master_list)
	display(contact_entry)

def display(x):
	print("=====================")
	print("Name :",x[0])
	print("Email :",x[1])
	print("Phone Number :",x[2])
	print("=====================")


"""def search_contact():
	search_term = input("Enter a search term : ")
	for i in master_list :
		if search_term in i : 
			print("Contact Found")
			display(i)
			break 
	else :
		print("Contact not found")"""

def display_all_contact():
	for i in master_list:
		display(i)

"""def update_contact():
	search_term = input("Enter A Search Term : ")
	for i in master_list :
		if search_term in i :
			print("Contact Found")
			current_contact = i 
			display(current_contact)
			change_choice = int(input("Press 1 for updating the name\nPress 2 for updating the email\nPress 3 for updating the Contact No.\nEnter a valid choice : "))
			changed_term = input("Enter Term : ")
			if change_choice == 1 :
				current_contact[0] = changed_term
			elif change_choice == 2 :
				current_contact[1] = changed_term
			elif change_choice == 3 :
				current_contact[2] = changed_term
			else :
				print("Invalid Input")
			change_index = master_list.index(i)
			master_list[change_index] = current_contact
			print("Contact Updated Successfuly")
			print(master_list)
			break
	else :
		print("Contact Not found")"""

def search_contact():
	search_term = input("Enter a search term : ")
	for i in master_list :
		if search_term in i : 
			print("Contact Found")
			display(i)
			return(i)
			break 
	else :
		print("Contact not found")

def update_contact():
	current_contact = search_contact()
	old_contact = current_contact
	change_choice = int(input("Press 1 for updating the name\nPress 2 for updating the email\nPress 3 for updating the Contact No.\nEnter a valid choice : "))
	changed_term = input("Enter Replacing Term : ")
	if change_choice == 1 :
		current_contact[0] = changed_term
	elif change_choice == 2 :
		current_contact[1] = changed_term
	elif change_choice == 3 :
		current_contact[2] = changed_term
	else :
		print("Invalid Input")
	change_index = master_list.index(old_contact)
	master_list[change_index] = current_contact
	print("Contact Updated Successfuly")
	print(master_list)

			
def delete_contact():
	delete=search_contact()
	master_list.remove(delete)
	print("Contact deleted Successfuly :")
	display_all_con()

master_list = [["Nitin","nitin@gmail.com","9765323233"],["Sunny","sunny@gmail.com","09876783434"],["Deep","deep@gmail.com","7532535465"]] #global variable

print("Welcome to My Phonebook")
opt_choice = input("Press 1 for Creating a Contact\nPress 2 for Searching a Contact\nPress 3 for Display all contact\nPress 4 for Updating a Contact\nPress 5 for Deleting a Contact\nEnter a Valid Choice : ")
if opt_choice == "1":
	create_contact()
elif opt_choice == "2":
	search_contact()
elif opt_choice == "3":
	display_all_contact()
elif opt_choice == "4":
	update_contact()
elif opt_choice == "5":
	delete_contact()
else : 
	print("Invalid Choice. Please restart the program") 



#["Nitin","nitin@gmail.com","9765323233"],["Sunny","sunny@gmail.com","09876783434"],["Deep","deep@gmail.com","7532535465"]

