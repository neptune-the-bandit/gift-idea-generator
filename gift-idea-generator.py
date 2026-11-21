gender = "Boy" #input('Birthday Boy or Birthday Girl: ')
interest = input('What is their current interest: ')
age = "18" #input('What is their age: ')
budget = (input('What is your budget (low, mid, expensive): '))


sports_low_boy = "Footbal Jersey"
sports_low_girl = "Sports fluffies"
sports_mid = "Favourite Sport Local Event Tickets"
sports_mid_girl = ""
sports_expensive = "Online-sold Sports Legend-signed item"
books_low = "A book from the current New York Times' Best Sellers List"
books_mid = "Favorite Book Series Complete Collection"
books_expensive = "Favoruite Book Collectors Edition"
cars_low = "A custom-made car printable"
cars_mid = "Car Expo Tickets"
cars_expensive = "Sports Car Test Drive"
computer_games_low = "Playstation or Steam Gift Card"
computer_games_mid = "New Gaming Mouse - Never enough of those!"
computer_games_expensive = "Favoruite Game Collectors Edition Figurine"

def sports():
    if interest == "sports" and budget == 'low':    
        print(f'An idea for your preferences: {sports_low_boy}')
    elif interest == "sports" and budget == "mid":
        print(f'An idea for your preferences: {sports_mid}')
    elif interest == "sports" and budget == "expensive":
        print(f'An idea for your preferences: {sports_expensive}')

def books():
    if interest == "books" and budget == 'low':    
        print(f'An idea for your preferences: {books_low}')
    elif interest == "books" and budget == "mid":
        print(f'An idea for your preferences: {books_mid}')
    elif interest == "books" and budget == "expensive":
        print(f'An idea for your preferences: {books_expensive}')

def cars():
    if interest == "cars" and budget == 'low':    
        print(f'An idea for your preferences: {cars_low}')
    elif interest == "cars" and budget == "mid":
        print(f'An idea for your preferences: {cars_mid}')
    elif interest == "cars" and budget == "expensive":
        print(f'An idea for your preferences: {cars_expensive}')

def games():
    if interest == "games" and budget == 'low':    
        print(f'An idea for your preferences: {computer_games_low}')
    elif interest == "games" and budget == "mid":
        print(f'An idea for your preferences: {computer_games_mid}')
    elif interest == "games" and budget == "expensive":
        print(f'An idea for your preferences: {computer_games_expensive}')

if interest == "sports":
    sports()
elif interest == "books":
    books()
elif interest == "cars":
    cars()
elif interest == "games":
    games()