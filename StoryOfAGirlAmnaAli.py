'''
Story of a girl lost in the woods
author: <Amna Ali>
course: ICS3UC
date: <04/10/2024>
'''
#first we start the story

print()

print("Once upon a time, a girl falls out of the sky, and lands in the middle of a forest. ")

print()

print("Do you want her to  get up and explore, or stay sitting down? ")

print()

#here we input the first choice

choice = input("Do you get up (a) or stay sitting (b)?:")

print()

#we have the first decision the user will make

if choice == "b":

    print("She ends up sitting there the whole night and passes out in exhaustion, GAME OVER")

elif choice == "a":

    print("She gets up, starts walking and comes across two roads.One leads to the sea, while the other leads towards a village. ")

    print()

    #now we have the second choice/decision the user will make

    choice2 = input("Do you go to sea (a) or to the village (b)?:")

    if choice2 == "a":

        print("She goes to sea. and the waves rise and sweep her away, GAME OVER")

    elif choice2 == "b":

        print()

        print("She goes down the pebbled path and comes across a town. She makes her way through and finds a festival going on, where she meets come new people.")

        print()

        #here we have the last and final choice the user will make

        choice3 = input("Does she go and explore with her new friends (a) or stay alone (b)?:")

        if choice3 == "b":

            print("She ends up getting lost at the festival and panics, GAME OVER")

        elif choice3 == "a":
            print()

            print("She goes along with the people, makes good friends with them and enjoys her time at the festival. ")

            print()

            print("Soon she wakes up, and realises it was all a dream.... END OF STORY!")

        #we keep an else statemnt in handy in case the user types something unexpected

        else:
            print("User error, choose either A or B")
