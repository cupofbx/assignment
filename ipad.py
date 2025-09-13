from turtle import *

def draw_ipad():
    speed(10)
    bgcolor("white")
    pensize(3)

    # 画外壳
    penup()
    goto(-150, 200)   # 左上角起点
    pendown()
    fillcolor("lightgrey")
    begin_fill()
    for _ in range(2):
        fd(300)   # 宽
        right(90)
        fd(400)   # 高
        right(90)
    end_fill()

    # 画屏幕
    penup()
    goto(-130, 180)
    pendown()
    fillcolor("black")
    begin_fill()
    for _ in range(2):
        fd(260)
        right(90)
        fd(360)
        right(90)
    end_fill()

    # 画 home 键
    penup()
    goto(0, -230)
    pendown()
    fillcolor("white")
    begin_fill()
    circle(15)
    end_fill()

    hideturtle()
    done()

draw_ipad()


