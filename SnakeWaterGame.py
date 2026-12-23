import numpy as np
# import pandas as pd

mapped = {"snake" : 2, "water" : 1, "gun" : 0}

while(True) : 
    comp_gen = np.random.randint(0, 3)
    input_choice = input("Enter Snake, Water or Gun, or Enter any other key to exit : ")
    input_choice = input_choice.lower()
    match input_choice : 
        case "snake" :
            input_choice = mapped["snake"]
            if input_choice == comp_gen : 
                print("Draw")
            elif comp_gen == 0 :  
                print("You lose!")
            else : 
                print("You win!")

        case "water" : 
            input_choice = mapped["water"]
            if input_choice == comp_gen : 
                print("Draw")
            elif comp_gen == 2 : 
                print("You Lose!")
            else : 
                print("You win!")

        case "gun" : 
            input_choice = mapped["gun"]
            if input_choice == comp_gen : 
                print("Draw")
            elif comp_gen == 1 : 
                print("You Lose!")
            else : 
                print("You win!")

        case _ : 
            print("Quitting the game...")
            break
