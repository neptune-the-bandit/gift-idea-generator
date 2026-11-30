import json
import re

# Import and load the JSON list and assign its contents to variable gifts
with open("gifts.json", "r") as file:
    gifts = json.load(file)

gifts_to_append = []
for gift in gifts:
    for interest in gift["interests"]:
        gifts_to_append.append(interest)
        
unique_gifts_setup = set(gifts_to_append)
unique_gifts_actual = ", ".join(unique_gifts_setup)
#print(unique_gifts_actual)



        
# Input collection
interests_error = "Please choose one of the available interests in our repository: "

while True:
    interest = input('What is their current interest: ')
    found = interest.lower() in unique_gifts_actual
    if found == False:
        print(f"{interests_error} {unique_gifts_actual}")
    else:
        break


#lines_one = 1
#skip_initial_comma_one = 0
#while skip_initial_comma_one <= lines_one:
#    interest = input('What is their current interest: ')
 #   for gift in gifts:
  #      found = interest.lower() in gift["interests"]
   #     if found == False:
    #        if skip_initial_comma_one > 0:
     #           interests_error += ", "
      #      interests_error += str(gift['interests'])
       #     print(interests_error)
       # else:
        #    skip_initial_comma_one += 1

age = int(input('What is their age: '))
while True:
    try:
        budget = float(input('What is your budget: '))
    except ValueError:
        print('Please type in a valid amount!')
        continue
    else:
        break



# Variable result compiles the final output to be printed.
# Lines and skip_initial_coma variables are needed to solve the issue with adding a comma before the first if statement result is printed.
result = "Some ideas for your gift: "
lines = 1
skip_initial_comma = 0
while skip_initial_comma <= lines:

    # Here is the actual filtering through the gifts via for loop and if statement.
    # Variable "result" is fed with each entry from the gifts.json that matches the conditions of the if statement.
    # Comma is added only if the skip_initial_coma variable is more than 0, which is not the case only for the first iteration.
    for gift in gifts:
        if gift["price"] <= budget and gift["max_age"] >= age >= gift["min_age"] and interest.lower() in gift["interests"]:
            if skip_initial_comma > 0:
                result += ", "                
            result += gift["name"]                       
            skip_initial_comma += 1
print(result)



