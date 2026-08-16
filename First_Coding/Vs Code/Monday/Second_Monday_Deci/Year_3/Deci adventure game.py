import time  # Importing time module to allow delays between printed messages
import random  # Importing random module to generate random outcomes later

global game_run, result, result_list, score, start_time, lose_time
# Declaring global variables to control the game flow and result
game_run = True  # Boolean variable to keep the game running
result_list = ["Congratulations! You beat him.", " Ooops! He beat you..."]
# Possible fight outcomes
result = "."  # Placeholder for the fight result

# Main game loop - runs as long as game_run is True
while (
    game_run == True
):  # Loop to keep the game running until the user chooses to stop playing

    score = 0  # Variable to track the player's score during the game

    def time_up():
        if time.time() - start_time >= lose_time:
            print_delay("⏰ Time's up! Game Over!")
            end_game()

    def print_delay(word):  # Function to print message and wait for 2 seconds
        print(word)
        time.sleep(2)  # Delay to give a storytelling effect

    def what_is_happening():  # The game starting point, sets the story scene
        global score
        global start_time, lose_time
        start_time = time.time()
        lose_time = 660  # 11 minutes
        print_delay("Welcome to my adventure game .")  # Greeting message
        print_delay("The mission is to find the treasure or the book of the" \
        " nature secrets ans science before the time is up")
        print_delay("You have 11 minute to exute this mission")
        print_delay("Your score is :" + str(score))  # Show initial score
        time.sleep(2)

        # Setting the scene with forest description
        print_delay(
            "You are walking through a vast forest, trees surround you and " \
            "their leaves dance with the gentle breeze."
        )
        print_delay(
            "Sunlight pierces through the branches, filling the place with a \
            warm and beautiful glow."
        )
        print_delay("The ground is covered with colorful blooming flowers.")
        print_delay(
            "As you walk calmly, suddenly you hear a faint sound coming from\
            behind the trees."
        )
        print_delay("You pause for a moment, and your heart starts to beat" \
        " faster.")
        time_up()
        print_delay("You have two choices:")
        print_delay("1- Approach the sound to discover its source.")
        print_delay("2- Keep walking and avoid the sound.")

        # User makes the first choice
        introduction = input("Choose:(1-2):").strip().lower()
        while introduction != "1" and introduction != "2":  # Input validation
            print_delay("Please enter a valid input")
            introduction = input("Choose:(1-2):").strip().lower()

        # Based on the choice, different paths are triggered
        if introduction == "1":
            time_up()
            approach_to_sound()
        elif introduction == "2":
            time_up()
            keep_walking("sound")

    def keep_walking(ignore):  # This function handles the path when the player
        # chooses to ignore the sound/tunnel/map/etc.
        global score, result
        global result_list
        global start_time, lose_time
        time_up()
        result_list = [
            "Congratulations! You beat him.",
            " Ooops! He beat you...",
        ]  # Re-defining the result list again for random fight outcomes
        result = random.choice(result_list)  # Randomly selecting fight result

        y_list = ["monster", "ghost", "alien", "beast"]  # List of creatures
        y = random.choice(y_list)  # Randomly choose one to appear later

        print_delay("you decided to keep walking ignoring" \
        " that " + str(ignore) + ".")  # Show the ignored danger
        print_delay("Your current score is " + str(score))
        print_delay("you kept walking till you reached cross roads")
        # Continue journey
        time_up()
        print_delay("Which road will you choose ?")  # Ask user for next path
        print_delay("The right road or the left road")
        print_delay("Type 1 to choose the right one")
        print_delay("Type 2 to choose the left one")

        keep_walk = input("Choose:(1-2):").strip().lower()
        while keep_walk != "1" and keep_walk != "2":  # Input validation
            print("Please enter a valid input")
            keep_walk = input("Choose:(1-2):").strip().lower()
            time_up()

        if keep_walk == "1":  # If right road chosen, enter tunnel
            time_up()
            enter_tunnel()
        elif keep_walk == "2":  # If left road, encounter creature
            time_up()
            print_delay("Your current score is " + str(score))
            print_delay("you followed the path till you found a " + str(y))
            time_up()
            print_delay("Oh no! What will you do now ?")
            print_delay("Type 1 to fight him")
            print_delay("Type 2 to run away..")

            monster_fight = input("Type:").strip().lower()
            while monster_fight != "1" and monster_fight != "2":
                # Validate input
                print_delay("Please enter a valid input")
                monster_fight = input("Choose:(1-2):").strip().lower()

            if monster_fight == "1":  # Fight the creature
                time_up()
                print_delay(result)  # Show result (win/lose)
                if result == "Congratulations! You beat him.":  # Win path
                    time_up()
                    print_delay(
                        "you followed your route till you reach the treasure "
                    )
                    score = score + 2
                    print_delay("Now your score is : " + str(score) + " .")
                    print_delay("Congratulations! You won the game.")
                    end_game()
                else:  # Lose path
                    score = score - 2
                    print_delay("Now your score is " + str(score) + ".")
                    print_delay("Ooops! You lost the game.")
                    end_game()
            elif monster_fight == "2":  # Run from monster
                print_delay("WHooh! You survived ...    + 1")
                score = score + 1
                time_up()
                print_delay("Your current score is " + str(score))
                print_delay("You continue walking till")
                approach_to_sound()  # Go back to the forest path

    def approach_to_sound():  # Function called if player approaches the sound
        global score
        global start_time, lose_time
        time_up()
        print_delay(
            "You notice a small entrance between the trees — it is a door" \
            "leading to a dark tunnel!   + 1"  # Describe mysterious entrance
        )
        score = score + 1
        print_delay("Your current score is " + str(score))
        time_up()
        print_delay(
            "Do you enter the tunnel to discover what's inside, or leave it" \
            "and continue keep walking in the forest?"  # Give two options
        )
        print_delay("Type 1 to Enter the tunnel.")  # Option 1
        print_delay("Type 2 to Leave the tunnel and keep walking.") # Option 2

        explore_sound = input("Type:").strip().lower()
        while explore_sound != "1" and explore_sound != "2":
            # Input validation
            print("Please enter a valid input")
            explore_sound = input("Type 1 or 2:").strip().lower()
        if explore_sound == "1":  # Enter the tunnel
            time_up()
            print_delay("+ 1")
            score = score + 1
            print_delay("Now your score is " + str(score) + ".")
            time_up()
            enter_tunnel()
        elif explore_sound == "2":  # Ignore and keep walking
            print_delay("Now your score is " + str(score) + ".")
            time_up()
            keep_walking("tunnel")

    def enter_tunnel():  # Function for exploring the dark tunnel
        global score
        global start_time, lose_time
        time_up()
        print_delay(
            "You find yourself in a cold, dark place. It is a tunnel that \
            leads to a stone door engraved with strange symbols.   + 1")
            # Setting scene
        score = score + 1
        print_delay("Your current score is " + str(score))
        time_up()
        print_delay(
            "Do you try to open it, or return to the light and rethink \
                your decision?"  # Give options
        )
        print_delay("Type 1 to Try to open the door.")  # Option 1
        print_delay("Type 2 to Return to the light.")  # Option 2

        tunnel = input("Type:").strip().lower()
        while tunnel != "1" and tunnel != "2":  # Validate input
            print("Please enter a valid input")
            tunnel = input("Type 1 or 2:").strip().lower()
        if tunnel == "1":  # If open the door
            time_up()
            score = score + 1
            print_delay("+ 1    Now your score is " + str(score) + ".")
            open_the_door()
        elif tunnel == "2":  # If return back
            time_up()
            print_delay("Now your score is " + str(score) + ".")
            print("you return to light")
            time_up()
            keep_walking("door")

    def open_the_door():  # Function called if the player chooses opening door
        global score
        global start_time, lose_time
        time_up()
        print_delay(
            "You slowly open the door and find behind it a small room \
                lit by faint candles."  # Describe the mysterious room
        )
        print_delay("In the center of the room, there's an old wooden chest.")
        # Chest appears
        print_delay("you opened the chest")  # Automatically open it
        print_delay("You find an old treasure map.")
        time_up()
        print_delay(" Do you take the map or leave it?")
        print_delay("Type 1 to Take the map")  # Option 1
        print_delay("Type 2 to Leave it and exit")  # Option 2

        if_you_open_the_door = input("Type:").strip().lower()
        while if_you_open_the_door != "1" and if_you_open_the_door != "2":
            # Validate it
            print("Please enter a valid input")
            if_you_open_the_door = input("Type 1 or 2:").strip().lower()

        if if_you_open_the_door == "1":  # Player takes the map
            time_up()
            score = score + 1
            print_delay("+ 1  Now your score is " + str(score))# raise score
            time_up()
            follow_map()  # Continue to next stage
        elif if_you_open_the_door == "2":  # Player leaves it
            time_up()
            print_delay("Now your score is " + str(score) + ".")
            keep_walking("map")  # Goes back to walking path

    def follow_map():  # Called if player chooses to follow the map
        global score
        global start_time, lose_time
        time_up()
        print_delay(
            "You begin to follow the ancient map, which leads you deeper "\
            " into the forest."  # Adventure continues deeper
        )
        print_delay(
            "The path becomes more mysterious, and the shadows grow thicker" \
            " the further you go."  # Building tension
        )
        print_delay(
            "After some time, you find a huge rock engraved with a symbol " \
            "matching the one on the map.  + 1"  # Map's clue is confirmed
        )
        score = score + 1
        print_delay("Your current score is " + str(score))
        print_delay("You discover a hidden entrance behind the rock.")
        time_up()
        print_delay("Shall you enter the opening?")  # Another decision
        print_delay("Type 1 to enter.")  # Option 1
        print_delay("Type 2 to go back.")  # Option 2

        follow_map_instruction = input("Type:").strip().lower()
        while follow_map_instruction != "1" and follow_map_instruction != "2":
            # Validate
            print("Please enter a valid input")
            follow_map_instruction = input("Type 1 or 2:").strip().lower()

        if follow_map_instruction == "1":  # Entering hidden passage
            time_up()
            print_delay("+ 1")
            score = score + 1
            print_delay("Your current score is " + str(score))
            time_up()
            enter_opening()
        elif follow_map_instruction == "2":  # Going back
            time_up()
            print_delay("Your current score is " + str(score))
            keep_walking("opening")

    def enter_opening():  # Function for consequnces of entering the opening
        global score, x, result
        global x_list, result_list
        global start_time, lose_time
        time_up()
        x_list = ["guard", "monster", "ghost", "alien"]
        # List of treasure protectors
        x = random.choice(x_list)  # Randomly choose an enemy
        result = random.choice(result_list)  # Randomly choose fight outcome
        time_up()
        print_delay(
            "You crawl through a narrow opening and arrive at an ancient " \
            "chamber deep underground   + 1 "  # Setting the mysterious scene
        )
        score = score + 1
        print_delay("Your current score is " + str(score))
        time_up()
        print_delay(
            "The walls are covered with ancient carvings, and in the center \
            of the room lies a golden chest." # Describing the treasure room
        )
        print_delay(
            "As you approach it, a " + str(x) + " suddenly appears!"
        )
        print_delay("Your current score is " + str(score))
        time_up()
        print_delay("Type 1 to fight him.")  # First option
        print_delay("Type 2 to Run away.")  # Second option
        print_delay("Type 3 to talk to him.")  # Third option: try diplomacy

        enter_the_opening = input("Type:").strip().lower()
        while (
            enter_the_opening != "1"
            and enter_the_opening != "2"
            and enter_the_opening != "3"
        ):  # Validate input
            print("Please enter a valid input")
            enter_the_opening = input("Type 1 or 2:").strip().lower()

        if enter_the_opening == "1":  # Fight scene
            print_delay(result)  # Show random fight result
            time_up()
            if result == "Congratulations! You beat him.":  # Player wins
                time_up()
                score = score + 1
                print_delay("Your current score is " + str(score))
                print_delay("you followed you road till you reach the" \
                " treasure  + 1")  # Describe win path
                score = score + 1
                time_up()
                print_delay("Now your score is : " + str(score) + " .")
                print_delay("Congratulations! You won the game")
                end_game()
            else:  # Player loses the fight
                score = score - 1
                print_delay("Now your score is " + str(score) + ".")
                # Decrease score
                print_delay("Ooops! You lost the game.")
                end_game()
        elif enter_the_opening == "2":  # Player runs away
            time_up()
            print_delay("WHooh! You survived ...     + 1")  # Survives
            score = score + 1
            print_delay("Now your score is " + str(score) + ".")
            time_up()
            print("You continue walking till")
            approach_to_sound()
        elif enter_the_opening == "3":  # Player tries to talk
            time_up()
            talk_to_guard()

    def talk_to_guard(): # Function to talk with the guard(treasure protector)
        global score
        global start_time, lose_time
        time_up()
        print_delay("You cautiously speak to the  " + str(x) + ".")
        print_delay("He asks: 'What do you want, stranger? Treasure" \
        " or knowledge?'")  # Gives player a choice
        time_up()
        print_delay("Type 1 to say: I want treasure.")  # Option 1
        print_delay("Type 2 to say: I want knowledge.")  # Option 2

        talk_with_guard = input("Type:").strip().lower()
        while talk_with_guard != "1" and talk_with_guard != "2":  # Validate
            print("Please enter a valid input")
            talk_with_guard = input("Type:").strip().lower()
        if talk_with_guard == "1":  # Player wants treasure
            time_up()
            treasure()
        elif talk_with_guard == "2":  # Player wants knowledge
            time_up()
            knowledge()

    def knowledge():  # Function for choosing knowledge as reward
        global score
        global start_time, lose_time
        time_up()
        print_delay(
            " He shows you an ancient book filled with the secrets " \
            "of nature and mysteries.   + 1"  # Knowledge reward scene
        )
        score = score + 2
        time_up()
        print_delay("Now your score is :" + str(score))# Increase score
        time_up()
        print_delay("Congratulations! You won the game")  # Win message
        end_game()

    def treasure():  # Function for choosing treasure as reward
        global score
        global start_time, lose_time
        time_up()
        print_delay(
            " He grants you the golden chest filled with jewels and" \
            " safely transports you out of the forest.  + 1"  # Treasure scene
        )
        score = score + 2
        time_up()
        print_delay("Now your score is :" + str(score)) # Increase score
        time_up()
        print_delay("Congratulations! You have won the game")  # Game won
        end_game()

    def end_game():  # This function is called at the end of the game
        global score, game_run  # Use the global variables score and game_run
        global start_time, lose_time
        # Ask the user if they want to play again
        end_the_game = input("Do you want to play the adventure " \
        "again? (yes - no): ").strip().lower()

        # Input validation: only accept 'yes' or 'no'
        while end_the_game != "yes" and end_the_game != "no":
            print("Please enter a valid input")  # Prompt user for valid input
            end_the_game = input(
                "Do you want to play the adventure again? (yes - no): "
            ).strip().lower()

        # If the player chooses to play again
        if end_the_game == "yes":
            print_delay("Great! Let's play again...")  # Restart message
            game_run = True  # Set game_run to True so the game loops again

        # If the player chooses to stop playing
        elif end_the_game == "no":
            print_delay("Thanks for playing. See you next time!")# End message
            game_run = False  # Set game to end

    what_is_happening()
