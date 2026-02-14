import random

def play():
    try:
        n = int(input("Enter number of players: "))
    except:
        return

    player_lists = []
    for i in range(n):
        numbers = random.sample(range(1, 91), 15)
        player_lists.append({"id": i + 1, "nums": numbers})
        print(f"Player {i+1}: {numbers}")

    pool = list(range(1, 91))
    random.shuffle(pool)

    for resultantTicket in pool:
        input(f"\nDraw: {resultantTicket} (Press Enter)")
        
        winners = []
        for player in player_lists:
            if resultantTicket in player["nums"]:
                player["nums"].remove(resultantTicket)
            
            if not player["nums"]:
                winners.append(player['id'])
        
        if winners:
            reveal = input("Game Over!, Do you want to reveal the winner(s)? (y/n): ")
            while True:
                if reveal.lower() == 'y':
                    winner_str = ", ".join([f"Player {wid}" for wid in winners])
                    print(f"Winner is: {winner_str}")
                    return
                elif reveal.lower() == 'n':
                    print("Winner is hidden.")
                    return
                else:
                    reveal = input("Invalid input. Please enter 'y' or 'n': ")

play()