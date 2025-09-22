import random

def get_user_choice():
    user_input = input("Enter your choice (stone, paper, scissor): ").lower()
    while user_input not in ['stone', 'paper', 'scissor']:
        print("Invalid choice. Please choose from stone, paper, or scissor.")
        user_input = input("Enter your choice (stone, paper, scissor): ").lower()
    return user_input

def get_computer_choice():
    return random.choice(['stone', 'paper', 'scissor'])

def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (user == 'stone' and computer == 'scissor') or \
         (user == 'paper' and computer == 'stone') or \
         (user == 'scissor' and computer == 'paper'):
        return "You win!"
    else:
        return "Computer wins!"

def play_game():
    print("Welcome to Stone Paper Scissor Game!")
    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        print(f"You chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")
        result = determine_winner(user_choice, computer_choice)
        print(result)
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != 'yes':
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    play_game()