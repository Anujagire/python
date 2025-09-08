
import random

print("Stone Paper Scissor Game")
print("Player vs Computer")

def get_choices():
    options = ["rock", "paper", "scissor"]
    while True:
        player_choices = input("Enter your choice (rock, paper, scissor): ").lower()
        if player_choices in options:
            break
        else:
            print("Invalid choice! Please choose rock, paper, or scissor.")
    computer_choice = random.choice(options)
    choices = {"player": player_choices, "computer": computer_choice}
    return choices
    
def check_win(player, computer):
    print(f"You choose {player}, Computer choose {computer}")
    if player == computer:
        return "It's a tie!"
    elif player == "rock":
        if computer == "scissor":
            return "Rock smashes scissor! You win!"
        else:
            return "Paper covers rock! You lose!"
    elif player == "paper":
        if computer == "rock":
            return "Paper covers rock! You win!"
        else:
            return "Scissor cuts paper! You lose!"
    elif player == "scissor":
        if computer == "paper":
            return "Scissor cuts paper! You win!"
        else:
            return "Rock smashes scissor! You lose!"

choices = get_choices()
result = check_win(choices["player"], choices["computer"])
print(result)
