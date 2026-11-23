while True:
    gender = input('Birthday Boy or Birthday Girl: ')
    if "boy" in gender.lower() or "girl" in gender.lower():
        break
    else:
        print("Please enter a valid input!!!")
        continue
interest = input('What is their current interest: ')
age = "18" #input('What is their age: ')
budget = (input('What is your budget (low, mid, expensive): '))


sports_low = "Footbal Jersey"
sports_low_girl = "Sports fluffies"
sports_mid = "Favourite Sport Local Event Tickets"
sports_mid_girl = "Custom Yoga Mat"
sports_expensive = "Online-sold Sports Legend-signed item"
sports_expensive_girl = "Deep Tissue Massage Gun for Athletes"
books_low = "A book from the current New York Times' Best Sellers List"
books_low_girl = "Sarah J. Mass Newest Release"
books_mid = "Favorite Book Series Complete Collection"
books_mid_girl = "A Court of Thorns and Roses Complete Collection"
books_expensive = "Favoruite Book Collectors Edition"
books_expensive_girl = "The Folio Society Limited Edition"
cars_low = "A custom-made car printable"
cars_low_girl = "Car key chain"
cars_mid = "Car Expo Tickets"
cars_mid_girl = "Car Brand Cofee Mug"
cars_expensive = "Sports Car Test Drive"
cars_expensive_girl = "World Endurance Racing Event tickets"
computer_games_low = "Playstation or Steam Gift Card"
computer_games_low_girl = "Minecraft Gift Card"
computer_games_mid = "New Gaming Mouse - Never enough of those!"
computer_games_mid_girl = "Favorite game-themed winter hoodie"
computer_games_expensive = "Favoruite Game Collectors Edition Figurine"
computer_games_expensive_girl = "Custom Console controller"

def sports():
    if interest.lower() == "sports" and budget.lower() == 'low':
        print(f'An idea for your preferences: {sports_low}')
    elif interest.lower() == "sports" and budget.lower() == "mid":
        print(f'An idea for your preferences: {sports_mid}')
    elif interest.lower() == "sports" and budget.lower() == "expensive":
        print(f'An idea for your preferences: {sports_expensive}')

def sportsGirl():
    if interest.lower() == "sports" and budget.lower() == 'low':
        print(f'An idea for your preferences: {sports_low_girl}')
    elif interest.lower() == "sports" and budget.lower() == "mid":
        print(f'An idea for your preferences: {sports_mid_girl}')
    elif interest.lower() == "sports" and budget.lower() == "expensive":
        print(f'An idea for your preferences: {sports_expensive_girl}')

def books():
    if interest.lower() == "books" and budget.lower() == 'low':
        print(f'An idea for your preferences: {books_low}')
    elif interest.lower() == "books" and budget.lower() == "mid":
        print(f'An idea for your preferences: {books_mid}')
    elif interest.lower() == "books" and budget.lower() == "expensive":
        print(f'An idea for your preferences: {books_expensive}')


def booksGirl():
    if interest.lower() == "books" and budget.lower() == 'low':
        print(f'An idea for your preferences: {books_low_girl}')
    elif interest.lower() == "books" and budget.lower() == "mid":
        print(f'An idea for your preferences: {books_mid_girl}')
    elif interest.lower() == "books" and budget.lower() == "expensive":
        print(f'An idea for your preferences: {books_expensive_girl}')

def cars():
    if interest.lower() == "cars" and budget.lower() == 'low':  
        print(f'An idea for your preferences: {cars_low}')
    elif interest.lower() == "cars" and budget.lower() == "mid":
        print(f'An idea for your preferences: {cars_mid}')
    elif interest.lower() == "cars" and budget.lower() == "expensive":
        print(f'An idea for your preferences: {cars_expensive}')

def carsGirl():
    if interest.lower() == "cars" and budget.lower() == 'low':  
        print(f'An idea for your preferences: {cars_low_girl}')
    elif interest.lower() == "cars" and budget.lower() == "mid":
        print(f'An idea for your preferences: {cars_mid_girl}')
    elif interest.lower() == "cars" and budget.lower() == "expensive":
        print(f'An idea for your preferences: {cars_expensive_girl}')

def games():
    if interest.lower() == "games" and budget.lower() == 'low':   
        print(f'An idea for your preferences: {computer_games_low}')
    elif interest.lower() == "games" and budget.lower() == "mid":
        print(f'An idea for your preferences: {computer_games_mid}')
    elif interest.lower() == "games" and budget.lower() == "expensive":
        print(f'An idea for your preferences: {computer_games_expensive}')

def gamesGirl():
    if interest.lower() == "games" and budget.lower() == 'low':   
        print(f'An idea for your preferences: {computer_games_low_girl}')
    elif interest.lower() == "games" and budget.lower() == "mid":
        print(f'An idea for your preferences: {computer_games_mid_girl}')
    elif interest.lower() == "games" and budget.lower() == "expensive":
        print(f'An idea for your preferences: {computer_games_expensive_girl}')

if interest.lower() == "sports" and "girl" in gender.lower():
    sportsGirl()
elif interest.lower() == "sports" and "boy" in gender.lower():
    sports()
elif interest.lower() == "books" and "girl" in gender.lower():
    booksGirl()
elif interest.lower() == "books" and "boy" in gender.lower():
    books()
elif interest.lower() == "cars" and "girl" in gender.lower():
    carsGirl()
elif interest.lower() == "cars" and "boy" in gender.lower():
    cars()
elif interest.lower() == "games" and "girl" in gender.lower():
    gamesGirl()
else:
    games()
