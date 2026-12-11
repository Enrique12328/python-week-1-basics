print("this thing finally works")
print("Enrique Moreno")

# Variable = A containber for a value (Striing, integer, float, boolean)
# A variable behaves as if it was the value it contains

name = input("what is your first name ?")
# this ask for a string input/ a word /string of characters

print("my first name is " + name )
# The plus sign means I am adding a variable into thew sentance
last_name = input("what is your last name?")
my_last_name = "your last name"
# A string variable is recognized by "" quotation marls either single ('') or double ("") and must be consistant. ("') this bad.
print("my first name is " +name + " my last name is " + last_name)

#number variables -- integers (whoel num), float (decimal num)
prompt = int(input("what is your age"))
age = 17
print("my age is " + str(age))
print(f"my age is {age}")
# type conversion is when we convert one type to another