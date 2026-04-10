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
