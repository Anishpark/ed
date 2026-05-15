import random

CHOICES = ["rock", "paper", "scissors"]
ICONS = {"rock": "🪨", "paper": "📄", "scissors": "✂️"}
BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}


def get_computer_choice():
    return random.choice(CHOICES)


def get_result(user, computer):
    if user == computer:
        return "tie"
    return "win" if BEATS[user] == computer else "lose"


def display_banner():
    print("\n" + "=" * 40)
    print("   🎮  ROCK - PAPER - SCISSORS GAME  🎮")
    print("=" * 40)


def display_scores(scores, round_num):
    print(f"\n📊 Scores after Round {round_num}:")
    print(f"   You      : {scores['You']}")
    print(f"   Computer : {scores['Computer']}")
    print(f"   Ties     : {scores['Ties']}")
    print("-" * 40)


def get_user_choice():
    while True:
        print("\nMake your move:")
        print("  1. 🪨  Rock")
        print("  2. 📄  Paper")
        print("  3. ✂️  Scissors")
        print("  0.    Quit")
        choice = input("\nEnter choice (1/2/3 or name): ").strip().lower()

        if choice in ["0", "quit", "exit", "q"]:
            return None

        if choice in ["1", "rock"]:
            return "rock"
        elif choice in ["2", "paper"]:
            return "paper"
        elif choice in ["3", "scissors"]:
            return "scissors"
        else:
            print("❌ Invalid choice! Please enter 1, 2, 3 or rock/paper/scissors.")


def play_round(scores, round_num):
    print(f"\n{'─' * 40}")
    print(f"  Round {round_num}")
    print(f"{'─' * 40}")

    user_choice = get_user_choice()
    if user_choice is None:
        return False

    computer_choice = get_computer_choice()
    result = get_result(user_choice, computer_choice)

    print(f"\n  You chose      : {ICONS[user_choice]}  {user_choice.capitalize()}")
    print(f"  Computer chose : {ICONS[computer_choice]}  {computer_choice.capitalize()}")
    print()

    if result == "win":
        print(f"  🎉 You WIN! {user_choice.capitalize()} beats {computer_choice}.")
        scores["You"] += 1
    elif result == "lose":
        print(f"  😔 Computer WINS! {computer_choice.capitalize()} beats {user_choice}.")
        scores["Computer"] += 1
    else:
        print(f"  🤝 It's a TIE! Both chose {user_choice}.")
        scores["Ties"] += 1

    return True


def display_final_result(scores, round_num):
    print("\n" + "=" * 40)
    print("          🏁  GAME OVER  🏁")
    print("=" * 40)
    print(f"  Total Rounds : {round_num}")
    print(f"  Your Wins    : {scores['You']}")
    print(f"  CPU Wins     : {scores['Computer']}")
    print(f"  Ties         : {scores['Ties']}")
    print("─" * 40)

    if scores["You"] > scores["Computer"]:
        print("  🏆  You are the OVERALL WINNER! Well done!")
    elif scores["Computer"] > scores["You"]:
        print("  🤖  Computer wins overall. Better luck next time!")
    else:
        print("  🤝  It's an overall TIE! Evenly matched!")
    print("=" * 40)


def play_game():
    display_banner()
    print("\nWelcome! Win rounds to beat the computer.")
    print("Enter 0 or 'quit' at any time to stop.\n")

    scores = {"You": 0, "Computer": 0, "Ties": 0}
    round_num = 0

    while True:
        round_num += 1
        keep_playing = play_round(scores, round_num)

        if not keep_playing:
            round_num -= 1
            print("\n👋 You chose to quit.")
            break

        display_scores(scores, round_num)

        again = input("\n▶  Play another round? (yes/no): ").strip().lower()
        if again not in ["yes", "y"]:
            break

    if round_num > 0:
        display_final_result(scores, round_num)
    else:
        print("\nNo rounds played. Goodbye!")


if __name__ == "__main__":
    play_game()
