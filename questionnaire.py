import json
from data_loader import questions

def questionnaire():
    user_input = []
    for question in questions:
        keys = []
        print()
        print(f'\n{question["sequence"]}')
        print(f'{question["question"]}')
        for key, value in question['answers'].items():
            print(f'\n{key}) {value}')
            keys.append(key)
        while True:
            user_response = input(f'\nPlease choose one of the above: ')
            if user_response.lower() not in keys:
                print("!!! Please type in a valid option!!!")
            else:
                user_input.append(user_response)
                break
    return(user_input)

