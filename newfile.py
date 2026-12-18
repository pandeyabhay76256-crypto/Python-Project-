import random
options= ['rock', 'paper' , 'scissors']

for i in range(1,5):
    print('\n Game : ' , i)
    player=input("choice:")
    for i in range(1):
        computer=random.choice(options) 
        print('Computer : ', computer) 
if player==computer:
   	     print('Tie!')
elif (player=='rock' and computer=='scissors') or (player=='paper' and computer=='rock') or (player=='scissors' and computer=='paper'):
            print('You win')
else:
        print('you loose')
   	