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
            valid_response_count = 0
            user_response = input(f'\nPlease make your choice: ')
            user_response_split = user_response.split(", ")
            for response in user_response_split:
                if response in keys:
                    valid_response_count += 1
                elif response not in keys:
                    print(f"\n!!!")
                    print(f'!!! {response} is an invalid choice, please try again !!!')
                    print("!!!")
                    continue
            if valid_response_count == len(user_response_split):
                user_input.append(user_response)
                break
    return(user_input)