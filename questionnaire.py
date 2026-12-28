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
        print(f'\nAnswer with: "1a", "2a", "3a" for single choice or "4a, 4b, 4c" for multiple.')
        while True:
            user_response = input(f'\nPlease make your choice: ')
            print(user_response)
            if user_response in keys:
                user_input.append(user_response)
                break
            else:
                print('!!! Please choose a valid response !!!')
    return(user_input)