def get_user_name():
	user_name = input("Enter your name:")
	return user_name

def get_user_age():
	while True:
		try:
			user_age_input = input("Enter your age: ")
			age = int(user_age_input)
			return age		
		except ValueError:
			print("Enter valid age again.")

def display_message(name, age ):
	print(f"Hello {name}, you are {age} years old.")

user_name=get_user_name()
user_age=get_user_age()

display_message(user_name, user_age)
