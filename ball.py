from turtle import Turtle

class BALL(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.shapesize(1)
        self.penup()
        self.goto(0,0)
        self.Y_cor = 10
        self.X_cor = 10
        self.move_speed = 0.1

    def ball_move(self):
        new_x = self.xcor() + self.X_cor
        new_y = self.ycor() + self.Y_cor
        self.goto(new_x, new_y) 

    def bounce_y(self):
        self.Y_cor *= -1    

    def bounce_x(self):
        self.X_cor *= -1
        self.move_speed * 1

    def reset(self):
        self.goto(0,0)
        self.move_speed = 0.1
        self.bounce_x()
        
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.r_score = 0
        self.l_score = 0
        self.update()

    def update(self):
        self.clear()
        self.goto(100, 200)   
        self.write(self.r_score, align="center", font= ("Courier", 50, "normal"))
        self.goto(-100, 200)
        self.write(self.l_score, align="center", font= ("Courier", 50, "normal"))  

    def L_score(self):
        self.l_score += 1   
        self.update()   

    def R_score(self):
        self.r_score += 1   
        self.update()   
    
