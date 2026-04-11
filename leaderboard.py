bronze_score = 15
silver_score = 20
gold_score = 25

def get_names(file_name):
    names = []
    leaderboard_file = open(file_name, "r")
    for line in leaderboard_file:
        leader_name = ""
        index = 0

        # TODO 1: build the leader name until the comma
        while line[index] != ",":
            leader_name = leader_name + line[index]
            index = index + 1

        # TODO 2: add the name to the list of names
        names.append(leader_name)

    leaderboard_file.close()

    # TODO 6: return the list of names
    return names

def get_scores(file_name):
    scores = []
    leaderboard_file = open(file_name, "r")
    for line in leaderboard_file:
        leader_score = ""
        index = 0

        # TODO 3: move index to the comma
        while line[index] != ",":
            index = index + 1

        # TODO 4: move one past the comma (first digit of score)
        index = index + 1

        # TODO 4 continued: build score characters until newline
        while line[index] != "\n":
            leader_score = leader_score + line[index]
            index = index + 1

        # TODO 5: add the score (as int) to list of scores
        scores.append(int(leader_score))

    leaderboard_file.close()

    # TODO 7: return the list of scores
    return scores


def update_leaderboard(file_name, leader_names, leader_scores, player_name, player_score):
    # TODO 8–11: insert the player in the right spot and keep only top 5

    for index in range(len(leader_scores)):         
        if player_score >= leader_scores[index]:    
            leader_names.insert(index, player_name)  
            leader_scores.insert(index, player_score)
            break

    if player_name not in leader_names:
        leader_names.append(player_name)
        leader_scores.append(player_score)

    # keep only top 5 entries
    if len(leader_names) > 5:                        
        leader_names.pop()       
        leader_scores.pop()      

    # TODO 12–13: write the updated leaderboard back to the file
    leaderboard_file = open(file_name, "w")

    for index in range(len(leader_names)):
        line = leader_names[index] + "," + str(leader_scores[index]) + "\n"
        leaderboard_file.write(line)

    leaderboard_file.close()


import turtle

def draw_leaderboard(high_scorer, leader_names, leader_scores, player_name, player_score):
    # existing code that draws the table of names/scores goes here
    # ...

    # TODO 14: show different message depending on whether player made leaderboard
    turtle.penup()
    turtle.goto(0, -200) 

    if high_scorer:
        turtle.write("Congratulations! You made the leaderboard!",
                     align="center", font=("Arial", 16, "bold"))
    else:
        turtle.write("Sorry, you did not make the leaderboard.",
                     align="center", font=("Arial", 16, "normal"))
        # TODO 15: display achievement level based on player_score
    if player_score >= gold_score:
        turtle.write("Gold achievement level!", align="center", font=("Arial", 16, "bold"))
    elif player_score >= silver_score:
        turtle.write("Silver achievement level!", align="center", font=("Arial", 16, "bold"))
    elif player_score >= bronze_score:
        turtle.write("Bronze achievement level!", align="center", font=("Arial", 16, "bold"))
    else:
        turtle.write("No achievement level this time. Keep trying!", align="center", font=("Arial", 16, "normal"))

