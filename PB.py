import random

# Guess Number Game
def guess_number_game():
    print("\n--- Guess Number Game ---")
    try:
        while True:
            secret = random.randint(1, 100)
            attempts = 0
            print("I'm thinking of a number between 1 and 100.")
            while True:
                guess = input_int("Guess the number (1-100): ", 1, 100)
                attempts += 1
                if guess < secret:
                    print("Too low! Try again.")
                elif guess > secret:
                    print("Too high! Try again.")
                else:
                    print(f"Correct! You guessed it in {attempts} attempt{'s' if attempts != 1 else ''}.")
                    break
            again = input_choice("Play again? (y/n): ", ["y", "n"])
            if again == 'n':
                print("Returning to games menu.\n")
                return
    except KeyboardInterrupt:
        print("\nExiting Guess Number Game and returning to menu.\n")
        return

def input_int(prompt, min_val, max_val):
    """Prompt the user for an integer between min_val and max_val (inclusive)."""
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

def input_choice(prompt, choices):
    """Prompt the user until they enter a valid choice from the list."""
    choices_str = "/".join(choices)
    while True:
        value = input(prompt).strip().lower()
        if value in choices:
            return value
        else:
            print(f"Invalid input. Please enter one of: {choices_str}")

# Rock Paper Scissors Game
def rps_round_result(user_choice, comp_choice):
    """Return 'win'/'lose'/'tie' for the user given choices in {'rock','paper','scissors'}."""
    if user_choice == comp_choice:
        return 'tie'
    wins = {
        ('rock', 'scissors'),
        ('scissors', 'paper'),
        ('paper', 'rock')
    }
    return 'win' if (user_choice, comp_choice) in wins else 'lose'

def rock_paper_scissors_game():
    print("\n--- Rock Paper Scissors ---")
    valid = ['rock', 'paper', 'scissors']
    stats = {'wins': 0, 'losses': 0, 'ties': 0}
    try:
        while True:
            user = input_choice("Enter your move (rock/paper/scissors): ", valid)
            comp = random.choice(valid)
            result = rps_round_result(user, comp)
            if result == 'win':
                stats['wins'] += 1
                print(f"You chose {user}. Computer chose {comp}. You win this round!")
            elif result == 'lose':
                stats['losses'] += 1
                print(f"You chose {user}. Computer chose {comp}. You lose this round.")
            else:
                stats['ties'] += 1
                print(f"You chose {user}. Computer chose {comp}. It's a tie.")
            print(f"Score -> Wins: {stats['wins']}, Losses: {stats['losses']}, Ties: {stats['ties']}")
            again = input_choice("Play another round? (y/n): ", ["y", "n"])
            if again == 'n':
                print("Exiting Rock Paper Scissors and returning to menu.\n")
                return
    except KeyboardInterrupt:
        print("\nExiting Rock Paper Scissors and returning to menu.\n")
        return

#Main Menu
def main_menu():
    menu = (
        "\nSelect a Function (1-3)\n"
        "1. Guess Number Game\n"
        "2. Rock Paper Scissors Game\n"
        "3. Exit"
    )
    try:
        while True:
            print(menu)
            choice = input_choice("Enter your choice: ", ['1', '2', '3'])
            if choice == '1':
                guess_number_game()
            elif choice == '2':
                rock_paper_scissors_game()
            elif choice == '3':
                print("Goodbye! Exiting program.")
                break
    except KeyboardInterrupt:
        print("\nReceived exit signal. Goodbye!")

def main():
    main_menu()

main()