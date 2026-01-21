from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.score = 1
        self.color("white")
        self.display_score()

    def display_score(self):
        self.goto(x= -235, y= 270)
        self.write(arg=f"Level: {self.score}", align="center",font=FONT)

    def update_score(self):
        self.clear()
        self.score += 1
        self.display_score()

    def game_over(self):
        self.goto(x=-0, y=0)
        self.write(arg=f"Game Over\nFinal Score: {self.score}", align="center", font=("Courier", 34, "normal"))



