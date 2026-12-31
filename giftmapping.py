# Everything that is ommitted via "#" is considered debugging code and is purposefuly not deleted!
from data_loader import giftslist, interestmapping
from questionnaire import questionnaire
from collections import Counter

if __name__ == "__main__":
    user_input = questionnaire()

def input_control():
    stop = 0
    while stop < 1:
        try:
            user_budget = float((input(f'\nWhats your budget: ')))
        except ValueError:
            print(f'\n!!! Please type in a valid number such as: "50" !!!')
        else:
            if isinstance(user_budget, float) and user_budget > 0:
                stop +=1
                break
    stop = 0
    while stop < 1:
        try:
            user_age = int((input(f'\nWhats the age of the person: ')))
        except ValueError:
            print('\n !!! Please type in a valid number such as: "30" !!!')
        else:
            if isinstance(user_age, int) and user_age > 0:
                stop +=1
                break
    return(user_age, user_budget)

def interests():
    interest_score_count = []
    for interest in interestmapping:   
        for input in user_input:
            for key, value in interest.items():
                if input not in key:
                    user_input_split = input.split(", ")
                    for response in user_input_split:
                        if response in key:
                            interest_score_count.append(value)
                else:
                    interest_score_count.append(value)
    return(interest_score_count)
        
#Counting top results
def counting():
    interest_score_count = interests()
    score_counted = Counter()
    for hit in interest_score_count:
        score_counted.update(hit)
    top_score = score_counted.most_common(5)
    top_score_final = []
    for hit in top_score:
        for next_hit in hit:
            if isinstance(next_hit, str):
                top_score_final.append(next_hit)
    return(top_score_final)
counting()

def top_hits():
    best_matched_present_announcer = []
    user_age, user_budget = input_control()
    top_three_final = counting()
    for entry in giftslist:
        best_matched_present_counter = 0
        for hit in top_three_final:
            if hit in (entry["interests"]):
                best_matched_present_counter += 1
        if best_matched_present_counter >= 2 and entry["max_age"] >= user_age >= entry["min_age"] and entry["price"] <= user_budget:
            best_matched_present_announcer.append(entry['name'])
        #else:
            #best_matched_present_counter = 0
    clean_best_matched_present_announcer = ", ".join(best_matched_present_announcer)
    print(f'\nGift ideas that match your parameters: {clean_best_matched_present_announcer}')
    print()
top_hits()