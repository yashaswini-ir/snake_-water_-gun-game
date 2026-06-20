import random 
game=['snake','water',"gun"]

computer=random.choice(game)

user=input('Enter tour choice: ').lower().strip()
print("User:", user)
print("Computer:", computer)
if user==computer:
    print("Game tied!!!!!!!!!")
elif user =='snake' and computer=='water':
    print("snake drinks the water!!.. user winsss...!!") #done
elif user =='snake' and computer=='gun':
    print("snake dies...!!.. computer winsss...!!")#done
elif user =='water' and computer=='snake':
    print("snake drinks the water!!.. computer winsss...!!")
elif user =='water' and computer=='gun':
    print("water wetss... then !!.. user winsss...!!")
elif user =='gun' and computer=='water':
    print("water wetss the gun... then !!.. computer winsss...!!")
elif user =='gun' and computer=='snake':
    print("snakes dies!!!!!!!.. user winsss...!!")
else:
    print("invalid choice !!!!!!")

