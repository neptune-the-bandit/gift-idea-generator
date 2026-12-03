import json

with open("questions.json", "r") as myquestions:
    questions = json.load(myquestions)

for question in questions:
    print(question["sequence"])
    print(question["question"])
    #print(question["answers"])