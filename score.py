from turtle import Screen
from paddle_move import Paddle
from ball import BALL, Score
import time



screen = Screen()
screen.tracer(0)
paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball = BALL()
score = Score()

screen.setup(width = 800, height= 600)
screen.bgcolor("maroon")
screen.title("PONG GAME!")



screen.listen()
screen.onkey(paddle.upward, "Up")
screen.onkey(paddle.downward, "Down")
screen.onkey(l_paddle.upward, "w")
screen.onkey(l_paddle.downward, "s")


game_on = True

while game_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.ball_move()

    if ball.ycor() > 290 or ball.ycor() < -290:
        ball.bounce_y()

    if ball.distance(paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()    


    if ball.xcor() > 390:
        ball.reset()
        score.L_score()

    if ball.xcor() < -390:
        ball.reset() 
        score.R_score()


screen.exitonclick()


