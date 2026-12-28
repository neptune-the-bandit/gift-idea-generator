import json
from data_loader import giftslist, interestmapping
from questionnaire import questionnaire
from collections import Counter

if __name__ == "__main__":
    user_input = questionnaire()
print(f'\nThis is user_input: {user_input}')
user_budget = int(input('Whats your budget: '))
user_age = int(input("Whats the age: "))
gift_suggestions = []
interest_score_count = []


for interest in interestmapping:   
    for key, value in interest.items():
        print(f'\nThis is key, value" {key, value}')
        if key in user_input:
            for entry in giftslist:
                for specificinterest in entry["interests"]:
                    if specificinterest in value and entry["max_age"] > user_age > entry["min_age"] and entry["price"] <= user_budget:
                       print(f'\nMatch found for key: {key} with value: {value}!: {entry["name"]}')
                       print(f'\nThe value to be appended: {value}')
                       interest_score_count.append(value)
                       break

print()
print(f'\nThis is interest_score_count: {interest_score_count}')
print()

score_counted = Counter()

for hit in interest_score_count:
    score_counted.update(hit)

print(f'\nThis is score_counted: {score_counted}')

top_three = score_counted.most_common(5)

print()
print(f'\nThis is top_three: {top_three}')
print()

top_three_final = []

tuple_type = type("mystring")
for hit in top_three:
    for next_hit in hit:
        print(next_hit)
        if type(next_hit) == tuple_type:
            top_three_final.append(next_hit)
print()
print(f'\nThis is top_three_final: {top_three_final}')
best_matched_present_announcer = []

def top_hits():
    global best_matched_present_announcer
    best_matched_present_counter = 0
    for entry in giftslist:
        for hit in top_three_final:
            if hit in tuple(entry["interests"]):
                print(f'\nMatch found for: {hit} in {entry["interests"]}')
                best_matched_present_counter += 1
        if best_matched_present_counter == 2 and entry["max_age"] > user_age > entry["min_age"] and entry["price"] <= user_budget:
            best_matched_present_announcer.append(entry['name'])
        else:
            best_matched_present_counter = 0
    

top_hits()
clean_best_matched_present_announcer = ", ".join(best_matched_present_announcer)
print(f'\nGift ideas that match your parameters: {clean_best_matched_present_announcer}')
