from data_loader import giftslist, interestmapping
from questionnaire import questionnaire
from collections import Counter

if __name__ == "__main__":
    user_input = questionnaire()
user_budget = int(input('Whats your budget: '))
user_age = int(input("And the person's age: "))
gift_suggestions = []
interest_score_count = []

for interest in interestmapping:   
    for key, value in interest.items():
        if key in user_input:
            for entry in giftslist:
                for specificinterest in entry["interests"]:
                    if specificinterest in value and entry["max_age"] > user_age > entry["min_age"] and entry["price"] <= user_budget:
                       interest_score_count.append(value)
                       break

score_counted = Counter()

for hit in interest_score_count:
    score_counted.update(hit)


top_three = score_counted.most_common(5)

top_three_final = []

tuple_type = type("mystring")
for hit in top_three:
    for next_hit in hit:
        if type(next_hit) == tuple_type:
            top_three_final.append(next_hit)


best_matched_present_announcer = []

def top_hits():
    global best_matched_present_announcer
    best_matched_present_counter = 0
    for entry in giftslist:
        for hit in top_three_final:
            if hit in tuple(entry["interests"]):
                best_matched_present_counter += 1
        if best_matched_present_counter == 2 and entry["max_age"] > user_age > entry["min_age"] and entry["price"] <= user_budget:
            best_matched_present_announcer.append(entry['name'])
        else:
            best_matched_present_counter = 0
    

top_hits()
clean_best_matched_present_announcer = ", ".join(best_matched_present_announcer)
print(f'\nGift ideas that match your parameters: {clean_best_matched_present_announcer}')
print()