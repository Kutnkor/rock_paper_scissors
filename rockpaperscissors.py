import random

moves = ["rock", "paper", "scissors"]

wins = 0
losses = 0

while True:
    computer = random.choice(moves)

    player = input("Enter your move (rock / paper / scissors): ").lower()

    if computer == "scissors" and player == "scissors":
        print(f"Computer chose {computer}, result: draw")
        print(f"{wins} games won, {losses} games lost")

    elif computer == "paper" and player == "paper":
        print(f"Computer chose {computer}, result: draw")
        print(f"{wins} games won, {losses} games lost")

    elif computer == "rock" and player == "rock":
        print(f"Computer chose {computer}, result: draw")
        print(f"{wins} games won, {losses} games lost")

    elif computer == "rock" and player == "paper":
        print(f"Computer chose {computer}, result: you won")
        wins += 1
        print(f"{wins} games won, {losses} games lost")

    elif computer == "scissors" and player == "rock":
        print(f"Computer chose {computer}, result: you won")
        wins += 1
        print(f"{wins} games won, {losses} games lost")

    elif computer == "paper" and player == "scissors":
        print(f"Computer chose {computer}, result: you won")
        wins += 1
        print(f"{wins} games won, {losses} games lost")

    elif computer == "scissors" and player == "paper":
        print(f"Computer chose {computer}, result: you lost")
        losses += 1
        print(f"{wins} games won, {losses} games lost")

    elif computer == "rock" and player == "scissors":
        print(f"Computer chose {computer}, result: you lost")
        losses += 1
        print(f"{wins} games won, {losses} games lost")

    elif computer == "paper" and player == "rock":
        print(f"Computer chose {computer}, result: you lost")
        losses += 1
        print(f"{wins} games won, {losses} games lost")
