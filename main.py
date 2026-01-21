import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.tracer(0)

turtle = Player()
scoreboard = Scoreboard()
car_manager = CarManager()



screen.listen()
screen.onkey(fun=turtle.move, key="Up")


FINISH_LINE_Y = 280
FINISH_LINE_X = -320


game_is_on = True
keep_creating = True


while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.create_car()
    car_manager.car_move()

    #Detect collision with car
    for car in car_manager.all_cars:
        if car.distance(turtle) < 30:
            game_is_on = False
            scoreboard.game_over()

    #Detect successful crossing
    if turtle.ycor() >= FINISH_LINE_Y:
        turtle.destination()
        scoreboard.update_score()
        car_manager.level_up_changes()


screen.exitonclick()

