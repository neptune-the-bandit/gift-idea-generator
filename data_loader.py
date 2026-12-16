# This file is meant as a single poin to serve all .json structures 
import json

with open("questions.json", "r") as myquestions:
    questions = json.load(myquestions)

with open("interestmapping.json", "r") as mapping:
    interestmapping = json.load(mapping)

with open("gifts.json", "r") as gifts:
    giftslist = json.load(gifts)