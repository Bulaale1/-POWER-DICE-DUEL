import random
xlist=['x','-','-','-','-','-','-','-','-','-','-','-','-']   #player x list 
olist=['o','-','-','-','-','-','-','-','-','-','-','-','-']  #player o list 
def rolling_dice():#roll the dice function 
    Min=1
    Max=6
    return random.randint(Min,Max)
    
def update_position(player_list,roll,player_name): #update function
    if player_name=='x' : #checking player's name
        for i in range(0,len(xlist)-1): #find the index of x in xlist
            if xlist[i]=='x':
                xposition=i #store x index in xposition variable
                player_list[xposition]='-' #replace 'x' value by '-'
        if (xposition + roll)>12:
            player_list[0]='x'
            print('Roll was too high,Player x has been sent to the start')
        else:
            player_list[xposition+roll]='x' #move x to x index(xposition) + roll that we get from rolling_dice function
    else:
        
        for j in range(0,len(olist)-1):
            if olist[j]=='o':
                Oposition=j
                player_list[Oposition]='-'
        if (Oposition + roll )>12:
            player_list[0]='o'
            print('Roll was too high,Player o has been sent to the start')
        else:
            player_list[Oposition+roll]='o'#move o to x index(xposition) + roll that we get from rolling_dice function
def displayingState(xlist,olist):#display the state of xlist and olist
    print("***********************************")
    print('player x: ',end="")
    for x in xlist:
        print(x,end=" ")
    print()
    print('player o: ',end="")
    for o in olist:
        print(o,end=" ")
    print()
    print("***********************************")
def checking_winner(xlist,olist):#check the winner 
    if xlist[12]=='x':
        
           return True
       
    elif olist[12]=='o':
        return True
        
    else:
        False
def mainFunction(): #mainfunction
   
    print('Players begin in the starting position')
    displayingState(xlist,olist)
    player_turn=1 #turn to go first,we can assign any number
    game_on=True
    while game_on:
        
        if player_turn%2==0:
            input("Player x press enter to roll")  
            xroll=rolling_dice()
            print("Player x rolled :",xroll)    #prints the number rolled by the x player
            update_position(xlist,xroll,'x')
            displayingState(xlist,olist)
            if(checking_winner(xlist,olist)):#if x has won print victory message and terminate the loop
                print('player x has won')
                break
        else:
            
            input("Player O press enter to roll")  
            oroll=rolling_dice()
            print("Player o rolled :",oroll)    #prints the number rolled by the o player
            update_position(olist,oroll,'o')
            displayingState(xlist,olist)
            if(checking_winner(xlist,olist)):#if o has won print victory message and terminate the loop
                print('player o has won')
                break
        player_turn=player_turn+1 #increment the turns so that the players can take turn by turn
mainFunction()  #call main function

                    
        
  
