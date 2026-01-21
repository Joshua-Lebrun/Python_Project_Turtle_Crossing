from turtle import Turtle
import random
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5


class CarManager(Turtle):
    def __init__(self):
        super().__init__()
        self.starting_move_distance = 5
        self.move_increment = 5
        self.starting_num_cars = 5
        self.car_increase_increment = 5
        self.all_cars = []




    def create_car(self):
        random_chance = random.randint(1,6)
        if random_chance == 1:
            new_car = Turtle("square")
            new_car.color(random.choice(COLORS))
            new_car.penup()
            new_car.seth(180)
            new_car.shapesize(stretch_wid=1, stretch_len=3)
            new_car.goto(300, random.randint(-230, 260))
            self.all_cars.append(new_car)





    def car_move(self):
        for car in self.all_cars:
            car.forward(self.starting_move_distance)



    def level_up_changes(self):
       self.reset_for_level()
       self.starting_num_cars += self.car_increase_increment
       self.starting_move_distance += self.move_increment



    def reset_for_level(self):
        self.create_car()
1
