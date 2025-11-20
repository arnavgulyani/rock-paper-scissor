# Create a program where the user plays Rock, Paper, Scissors against the 🖥️     . The game continues until either the user or the 🖥️      wins 3 rounds.
import random
user_input = 0
user_score = 0
comp_score = 0

while user_score < 5 and comp_score < 5: 
    comp_input = random.choice(["✊", "🖐️", "✌️"])
    user_input = (input("Press R for ✊  P for 🖐️ and S for ✌️  : ").upper())
    
    if user_input == "R" and comp_input == "🖐️":
        comp_score += 1
        print("🖥️  : ", comp_input)
        print ("🖥️  Wins")
        print ("You : ", user_score, "    🖥️  : ", comp_score)
        
    elif user_input =="R" and comp_input =="✌️":
        user_score += 1
        print("🖥️  : ", comp_input)
        print("You Win")
        print("You : ", user_score, "   🖥️  : ", comp_score)
        
        
    elif user_input =="P" and comp_input =="✌️":
        comp_score += 1
        print("🖥️  : ", comp_input)
        print ("🖥️  Wins")
        print ("You : ", user_score, "    🖥️  : ", comp_score)

    elif user_input =="P" and comp_input =="✊":
        user_score += 1
        print("🖥️  : ", comp_input)
        print("You Win")
        print("You : ", user_score, "    🖥️  : ", comp_score)

    elif user_input =="S" and comp_input =="✊":
        comp_score += 1
        print("🖥️  : ", comp_input)
        print ("🖥️  Wins")
        print ("You : ", user_score, "    🖥️  : ", comp_score)

    elif user_input =="S" and comp_input =="🖐️":
        user_score += 1
        print("🖥️  : ", comp_input)
        print("You Win")
        print("You : ", user_score, "    🖥️  : ", comp_score)
    
    elif (user_input == "R" and comp_input == "✊") or \
         (user_input == "P" and comp_input == "🖐️") or\
         (user_input == "S" and comp_input == "✌️"):
        print("🖥️  : ", comp_input)
        print("Tie")
        print("You : ", user_score, "    🖥️  : ", comp_score)

    
    else:
        print ("Invalid Command! Try Again")
    
    
if comp_score > user_score:
    print("You Lose! 😔")
else:
    print("You Won! 🎉")

print("Thanks for Playing!")

input("Press Enter to Exit")
    
    
     
        