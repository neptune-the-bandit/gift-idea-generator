# Everything that is ommitted via "#" is considered debugging code and is purposefuly not deleted!
from data_loader import giftslist, interestmapping
from questionnaire import questionnaire
from collections import Counter

if __name__ == "__main__":
    user_input = questionnaire()

# Two loops to control the input validation
def input_control():
    int_type = type(9)
    stop = 0
    while stop < 1:
        try:
            user_budget = int((input(f'\nWhats your budget: ')))
        except ValueError:
            print(f'\n!!! Please type in a valid number in the following example: "50" !!!')
        else:
            if type(user_budget) == int_type:
                stop +=1
                break
    stop = 0
    while stop < 1:
        try:
            user_age = int((input(f'\nWhats the age of the person: ')))
        except ValueError:
            print('!!! Please type in a valid number in the following format: "30" !!!')
        else:
            if type(user_age) == int_type:
                stop +=1
                break
    return(user_age, user_budget)

#input_control()

#gift_suggestions = []


def interests():
    interest_score_count = []
    for interest in interestmapping:   
        for key, value in interest.items():
            if key in user_input:
                #print(f'Match found for key, value: {key, value}')
                interest_score_count.append(value)

        for input in user_input:
            #print(f'This is input: {input}')
            for key, value in interest.items():
                #print(f'This is key, value: {key, value}')
                if input not in key:
                    user_input_split = input.split(", ")
                    for response in user_input_split:
                        #print(f'This is response: {response}')
                        if response in key:
                            #print(f'Match found for key, value: {key, value}')
                            interest_score_count.append(value)
    return(interest_score_count)
#interests()
        
#Counting top results
def counting():
    interest_score_count = interests()
    score_counted = Counter()
    #print(f'This is interest_score_count: {interest_score_count}')
    #print(f'This is score_counted: {score_counted}')
    for hit in interest_score_count:
        score_counted.update(hit)
    top_three = score_counted.most_common(5)
    top_three_final = []
    tuple_type = type("mystring")
    for hit in top_three:
        for next_hit in hit:
            if type(next_hit) == tuple_type:
                top_three_final.append(next_hit)
    #print(f'This is top_three_final: {top_three_final}')
    return(top_three_final)
counting()



def top_hits():
    best_matched_present_announcer = []
    user_age, user_budget = input_control()
    top_three_final = counting()
   #global best_matched_present_announcer
    best_matched_present_counter = 0
    for entry in giftslist:
        for hit in top_three_final:
            if hit in tuple(entry["interests"]):
                best_matched_present_counter += 1
        if best_matched_present_counter == 2 and entry["max_age"] >= user_age >= entry["min_age"] and entry["price"] <= user_budget:
            best_matched_present_announcer.append(entry['name'])
        else:
            best_matched_present_counter = 0
    clean_best_matched_present_announcer = ", ".join(best_matched_present_announcer)
    print(f'\nGift ideas that match your parameters: {clean_best_matched_present_announcer}')
    print()
top_hits()

