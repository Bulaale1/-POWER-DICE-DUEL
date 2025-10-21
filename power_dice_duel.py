

#   🎮 POWER DICE DUEL 🎲

import random

def roll_dice ():

    return random.randint(1,6)
#Defend or Attack function
def defend_attack(choice, player_hp, opponent_hp, rolle_value):
    if choice =='defend':
        player_hp += rolle_value
    elif choice =="attack":
        opponent_hp -= rolle_value
    else:
        print("⚠️ Invalid choice — turn skipped.")
    return player_hp,opponent_hp

def main():
    print("✨🌟 Welcome to 🌟✨")
    print("🎮 POWER DICE DUEL 🎲🎲🎲")
    print("⚔️  First to reduce your opponent’s health to 💀 0 wins!\n")

    game_is_on = True
    zoom_hp = 10
    boom_hp = 10
    players = ['BOOM','ZOOM']
    turn = random.choice(players)
    zoom_win = 0
    boom_win = 0

#The main game logic

    while game_is_on:
        while zoom_hp > 0 and boom_hp>0:

            print("\n---------------------------------------------")
            print(f"💙 Zoom HP: {zoom_hp}  |  🔥 Boom HP: {boom_hp}")
            print("---------------------------------------------\n")

            player = turn
            opponent = 'ZOOM' if player =="BOOM" else 'BOOM'
            input(f"{player} press enter to roll the dice : ")
            rolled_value = roll_dice()
            print(f'{player} rolled {rolled_value}')
            choice = input(f'{player} enter your choice attack/defend: ').lower().strip()

            if player =='ZOOM':

                zoom_hp,boom_hp = defend_attack(choice,zoom_hp,boom_hp,rolled_value)

            else:
                boom_hp,zoom_hp = defend_attack(choice,boom_hp,zoom_hp,rolled_value)
            

            turn = opponent

        print("\n===========================")
        
        if zoom_hp <= 0:
            print("💥 Boom wins the duel! 💥")
            zoom_win += 1
        else:
            print("💥 Zoom wins the duel! 💥")
            boom_win += 1
        print("===========================")     
        again = input('Would you like to play again? type yes or no : ') 

        if again.lower().strip() =='yes':
            zoom_hp = 10
            boom_hp = 10
        else:
            game_is_on = False

    #End of the game!   
    print('\n')
    print("---------------------------------------------\n")
    print('📊📊📊 🎮🎮🎮Game Stats 🎮🎮🎮📊📊📊')
    print(f"rounds played: {zoom_win + boom_win} ")
    print(f"rounds won by ZOOM: {zoom_win} ")
    print(f"rounds won by BOOM: {boom_win} ")
    print('\n')
    print("---------------------------------------------\n")

    if zoom_win > boom_win:
        
        print("🏆🎉 Overall Winner: ZOOM! 🥇🥇🥇")
    elif boom_win > zoom_win:
        print("🏆🎉 Overall Winner: BOOM! 🥇🥇🥇")
    else:
        print("🤝 It's a tie ⚖️ !")



main()





