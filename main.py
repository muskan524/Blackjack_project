import random
from art import logo

jack = 10
queen = 10
king = 10
ace = 11

def deal_cards():
    cards = [ace, 2, 3, 4, 5, 6, 7, 8, 9, 10, jack, queen, king]
    card = random.choice(cards)
    return card


def calculate_score(cards):
    '''take a list and find the score'''
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def play_game():
    print(logo)
    user_cards = []

    computer_cards = []

    user_score = -1
    computer_score = -1

    is_game_over = False

    for _ in range(2):
        user_cards.append(deal_cards())
        computer_cards.append(deal_cards())

    while not is_game_over:

        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"user card = {user_cards} and current score: {user_score}")
        print(f"computer's 1st card = {computer_cards[0]} ")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal = input("type 'y' to get another card, type 'n' to pass")
            if user_should_deal == 'y':
                user_cards.append(deal_cards())
            else:
                is_game_over = True

    def compare(u_score, c_score):
        if c_score == u_score:
            return "Draw"
        elif c_score == 0:
            return "lose , opponent has a blackjack"
        elif u_score == 0:
            return "Win with a blackjack"
        elif u_score > 21 :
            return "u went over, u lose"
        elif c_score > 21:
            return "opponent went over , u wins"
        elif u_score > c_score:
            return "You wins"
        else:
            return "You lose"

    while computer_score != 0 and computer_score < 17 :
        computer_cards.append(deal_cards())
        computer_score = calculate_score(computer_cards)

    print(f"your final hand: {user_cards} , final score: {user_score}")
    print(f"computer final hand: {computer_cards} , final score: {computer_score}")

    print(compare(user_score,computer_score))

while input("do you want to play a game of blackjack , type 'y' for yes and type 'n' for no") == "y":
    print("\n" * 20)
    play_game()