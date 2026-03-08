from turtle import *

t = Turtle()
t.color("blue")
t.width(5)
t.shape("turtle")
t.pendown()
t.speed(3)

def draw(x, y):
    t.goto(x, y)

t.ondrag(draw)

def move(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

scr = t.getscreen()
scr.onscreenclick(move)

t.ondrag(draw)

def setGreen():
    t.color("green")


scr.onkey(setGreen, "1")

scr.onscreenclick(move)
scr.listen()

def setRed():
    t.color("red")


scr.onkey(setRed, "2")

scr.onscreenclick(move)


def setBlue():
    t.color("blue")


scr.onkey(setBlue, "3")

scr.onscreenclick(move)


def stepRight():
    t.goto(t.xcor() + 5, t.ycor())

scr.onkey(stepRight, "Right")

def stepLeft():
    t.goto(t.xcor() - 5, t.ycor())

scr.onkey(stepLeft, "Left")

def stepUp():
    t.goto(t.xcor(), t.ycor() + 5)

scr.onkey(stepUp, "Up")

def stepDown():
    t.goto(t.xcor(), t.ycor() -5)

scr.onkey(stepDown, "Down")
scr.onscreenclick(move)

def setBf():
    t.begin_fill()


def setEf():
    t.end_fill()

scr.onkey(setEf, "5")
scr.onkey(setBf, "4")


