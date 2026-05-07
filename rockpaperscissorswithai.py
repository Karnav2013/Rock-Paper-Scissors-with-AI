import random
import colorama
from colorama import Fore, Style

colorama.init(autoreset=True)

moves = ["rock", "paper", "scissors"]

player_score = 0
ai_score = 0

player_history = []

def get_player_move():

    while True:

        move = input(
            Fore.GREEN +
            "\nChoose Rock, Paper, or Scissors: "
        ).lower().strip()

        if move in moves:
            return move

        else:
            print(
                Fore.RED +
                "Invalid move! Try again."
            )

def ai_move():
    if len(player_history) >= 3:
        rock_count = player_history.count("rock")
        paper_count = player_history.count("paper")
        scissors_count = player_history.count("scissors")

        if rock_count > paper_count and rock_count > scissors_count:
            prediction = "rock"

        elif paper_count > rock_count and paper_count > scissors_count:
            prediction = "paper"

        else:
            prediction = "scissors"

        if prediction == "rock":
            return "paper"

        elif prediction == "paper":
            return "scissors"

        else:
            return "rock"

    return random.choice(moves)

def determine_winner(player, ai):
    global player_score
    global ai_score

    print(Fore.CYAN + f"\nYou chose: {player}")
    print(Fore.MAGENTA + f"AI chose: {ai}")

    if player == ai:

        print(Fore.YELLOW + "It's a draw!")

    elif (
        (player == "rock" and ai == "scissors")
        or
        (player == "paper" and ai == "rock")
        or
        (player == "scissors" and ai == "paper")
    ):

        print(Fore.GREEN + "You win this round!")

        player_score += 1

    else:

        print(Fore.RED + "AI wins this round!")

        ai_score += 1

def show_score():

    print(Fore.CYAN + "\n===== SCOREBOARD =====")

    print(Fore.GREEN + f"Player Score : {player_score}")
    print(Fore.RED + f"AI Score     : {ai_score}")

def show_history():

    print(Fore.YELLOW + "\nYour Move History:")

    if len(player_history) == 0:
        print("No moves yet.")

    else:
        for index, move in enumerate(player_history, start=1):
            print(f"{index}. {move}")

print(
    Fore.CYAN +
    Style.BRIGHT +
    "\n===== ROCK PAPER SCISSORS WITH AI ====="
)

print(
    Fore.YELLOW +
    "\nThe AI will study your moves and try to predict them!"
)


while True:
    player_move = get_player_move()
    player_history.append(player_move)
    computer_move = ai_move()
    determine_winner(player_move, computer_move)
    show_score()
    show_history()

    play_again = input(
        Fore.MAGENTA +
        "\nPlay another round? (yes/no): "
    ).lower().strip()

    if play_again != "yes":

        print(
            Fore.CYAN +
            "\nFinal Scores:"
        )

        show_score()


        if player_score > ai_score:

            print(
                Fore.GREEN +
                "\nCongratulations! You defeated the AI!"
            )

        elif ai_score > player_score:

            print(
                Fore.RED +
                "\nThe AI defeated you!"
            )

        else:

            print(
                Fore.YELLOW +
                "\nThe game ended in a draw!"
            )

        print(
            Fore.CYAN +
            "\nThanks for playing!"
        )

        break