
import random
def x_o(mylist, player_name, steps, player_x_index, player_o_index):
    if player_name == 'x':
        mylist[player_x_index] = '-'
        player_x_index += steps
        if player_x_index == len(mylist) - 1:
            mylist[player_x_index] = 'x'
            return mylist, player_x_index, player_o_index
        elif player_x_index > len(mylist) - 1:
            print(f"{player_name} overshoots and was sent to the start!")
            player_x_index = 0
            mylist[player_x_index] = 'x'
            return mylist, player_x_index, player_o_index
        else:
            if mylist[player_x_index] !='-':

                player_o_index = 0
                print('O was kicked out by X')
                mylist[player_o_index] = 'o'
                mylist[player_x_index] = 'x'

            else:
                mylist[player_x_index] = 'x'
 
            return mylist, player_x_index, player_o_index
    else:
        mylist[player_o_index] = '-'
        player_o_index += steps
        if player_o_index == len(mylist) - 1:
            mylist[player_o_index] = 'o'
            return mylist, player_x_index, player_o_index
        elif player_o_index > len(mylist) - 1:
            print(f"{player_name} overshoots and was sent to the start!")
            player_o_index = 0
            mylist[player_o_index] = 'o'
            return mylist, player_x_index, player_o_index
        else:
            if mylist[player_o_index] !='-':

                player_x_index = 0
                mylist[player_o_index] ='x'
                print('X was kicked out by O')
                mylist[player_o_index] = 'o'
                
            else:
                mylist[player_o_index] = 'o'
           
            return mylist, player_x_index, player_o_index

def roll_dice():
    return random.randint(1, 6)

def main():
    game_is_on = True
    mylist = ["-"] * 10
    player_x_index = 0
    player_o_index = 0
    turn = random.randint(0,1)
    on = True
    x_wins = 0
    o_wins = 0

    print("\n" + "=" * 40)
    print("🎮  Welcome to the X vs O Race Game  🎮")
    print("=" * 40)
    print("▶️  First to reach the end (right side) wins!\n")
   
    while on :
        while game_is_on:
            current_player = 'x' if turn % 2 == 0 else 'o'
            input(f"🎲 It's {current_player}'s turn. Press Enter to roll the dice...")
            steps = roll_dice()
            # print(f"You rolled a {steps}!")
            print(f"🎲 {current_player} rolled a {steps}!\n")

            if turn % 2 == 0:
                mylist, player_x_index, player_o_index = x_o(mylist, 'x', steps, player_x_index, player_o_index)
            else:
                mylist, player_x_index, player_o_index = x_o(mylist, 'o', steps, player_x_index, player_o_index)

            # print("Board:", " ".join(mylist))
            print("📍 Current Board:")
            print(" ".join(mylist))
            print()  # add spacing

            if mylist[-1] == 'x':
                # print("X won the game!")
                print(f"🏁 Player {current_player} reached the finish line!")
                print(f"🎉 {current_player} wins this round!\n")
                x_wins +=1
                game_is_on = False
            elif mylist[-1] == 'o':
                print(f"🏁 Player {current_player} reached the finish line!")
                print(f"🎉 {current_player} wins this round!\n")
                o_wins += 1
                game_is_on = False

            turn += 1
        again = input("🔁 Would you like to play again? (Yes/No): ").strip().lower()
        if again.lower()=='yes':
            mylist = ["-"] * 10
            player_x_index = 0
            player_o_index = 0
            turn = 0
            game_is_on = True
            
        else:
            print("\n📊 Game Summary")
            print("-" * 30)
            print(f"🕹️  Rounds played: {x_wins + o_wins}")
            print(f"❌ Rounds won by X: {x_wins}")
            print(f"⭕ Rounds won by O: {o_wins}")
            if x_wins > o_wins:
                print("🏆 Overall Winner: Player X")
            elif o_wins > x_wins:
                print("🏆 Overall Winner: Player O")
            else:
                print("🤝 It's a tie!")
            game_is_on = False
            on = False
main()



