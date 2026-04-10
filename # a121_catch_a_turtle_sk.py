# a121_catch_a_turtle_sk.py

# ---- import statements ----
import turtle as trtl
import random as rand
import leaderboard as lb


# ---- game configuration ----
spot_color = "pink"
spot_size = 2
spot_shape = "circle"

# screen size: 400 (width) x 300 (height)
# so x in [-200, 200], y in [-150, 150]
x_min = -200
x_max = 200
y_min = -150
y_max = 150

score = 0  # global score variable

font_setup = ("Arial", 20, "normal")  # font for score and timer

# countdown variables
timer = 30          # change to 5 while testing if you want
timer_up = False    # becomes True when time runs out

# customization: color stamps
colors = ["red", "orange", "yellow", "green", "blue", "purple", "cyan", "magenta"]

# customization: shrinking shape
sizes = [2, 1.5, 1, 0.75, 0.5]

# leaderboard variables
leaderboard_file_name = "a122_leaderboard.txt"
player_name = input ("Please enter your name:")


# ---- initialize turtles ----
wn = trtl.Screen()
wn.bgcolor("lightblue")  # customization: background color

# main game turtle
spot = trtl.Turtle()
spot.shape(spot_shape)
spot.shapesize(spot_size)
spot.fillcolor(spot_color)
spot.penup()
spot.speed(0)

# score writer turtle
score_writer = trtl.Turtle()
score_writer.hideturtle()
score_writer.penup()
score_writer.goto(0, 130)   # top-center

# countdown writer turtle
counter = trtl.Turtle()
counter.hideturtle()
counter.penup()
counter.goto(0, 100)        # near the score

# ---- game functions ----
def add_color_stamp():
    """Customization: leave a random colored stamp at current spot position."""
    original_color = spot.fillcolor()
    new_color = rand.choice(colors)
    spot.fillcolor(new_color)
    spot.stamp()
    spot.fillcolor(original_color)

def change_size():
    """Customization: change the size of the shape each time it is clicked."""
    new_size = rand.choice(sizes)
    spot.shapesize(new_size)

def change_position():
    new_xpos = rand.randint(x_min, x_max)
    new_ypos = rand.randint(y_min, y_max)

    spot.hideturtle()
    spot.goto(new_xpos, new_ypos)
    spot.showturtle()

def update_score():
    global score
    score += 1
    score_writer.clear()
    score_writer.write(score, font=font_setup)


# manages the leaderboard for top 5 scorers
def manage_leaderboard():
    global score
    global spot

    leader_names_list = lb.get_names(leaderboard_file_name)
    leader_scores_list = lb.get_scores(leaderboard_file_name)

    if len(leader_scores_list) < 5 or score >= leader_scores_list[4]:
        lb.update_leaderboard(leaderboard_file_name, leader_names_list,
                              leader_scores_list, player_name, score)
        lb.draw_leaderboard(True, leader_names_list, leader_scores_list, spot, score)
    else:
        lb.draw_leaderboard(False, leader_names_list, leader_scores_list, spot, score)


def countdown():
    global timer, timer_up
    counter.clear()
    if timer <= 0:
        counter.write("Time's Up", font=font_setup)
        timer_up = True
        manage_leaderboard()
    else:
        counter.write(timer, font=font_setup)
        timer -= 1
        wn.ontimer(countdown, 1000)


def spot_clicked(x, y):
    global timer_up
    if not timer_up:
        update_score()
        add_color_stamp()  # customization: stamp
        change_size()      # customization: shrink/change size
        change_position()
    else:
        spot.hideturtle()

# ---- events ----
spot.onclick(spot_clicked)
wn.ontimer(countdown, 1000)

wn.mainloop()
