import json
from data_loader import giftslist, interestmapping
from questionnaire import questionnaire
from collections import Counter

if __name__ == "__main__":
    user_input = questionnaire()
user_budget = 20 #int(input('Whats your budget: '))
user_age = 20 #int(input("Whats the age: "))
gift_suggestions = []
interest_score_count = []
score_counted = Counter()


for interest in interestmapping:   
    for key, value in interest.items():
        if key in user_input:
            for entry in giftslist:
                for specificinterest in entry["interests"]:
                    if specificinterest in value and entry["max_age"] > user_age > entry["min_age"] and entry["price"] <= user_budget:
                       print(f'Match found for key: {key} with value: {value}!: {entry["name"]}')
                       print(value)
                       print(entry['name'])
                       interest_score_count.append(value)
                       break
                    

for interest_score in interest_score_count:
    score_counted.update(interest_score)

print(score_counted.most_common(3))