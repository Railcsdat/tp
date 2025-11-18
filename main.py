from turtle import Turtle, Screen
import colorgram, turtle, random
colors = colorgram.extract('DH-painting.jpg', 30)


screen = Screen()
timmy = Turtle()
turtle.colormode(255)
turtle.setup(500, 500)
timmy.speed("fastest")
timmy.shape("turtle")
timmy.teleport(-screen.window_width() / 2 + 20, -screen.window_width() / 2 + 20)

colors_to_sort = []
colors_to_use = []

for i in range(len(colors)):
   current_color = colors[i].rgb.r, colors[i].rgb.g, colors[i].rgb.b
   colors_to_sort.append(current_color)

for color in colors_to_sort:
    r,g,b = color
    if r > 240 and g > 240 and b > 240:
        pass
    else:
        colors_to_use.append(color)

y_increase = -screen.window_height() / 2 + 20
timmy.penup()

for _ in range(10):

    for _ in range(10):
        t_color = random.choice(colors_to_use)
        timmy.fillcolor(t_color)
        timmy.pencolor(t_color)
        timmy.begin_fill()
        timmy.circle(12)
        timmy.end_fill()
        timmy.fd(50)


    y_increase += 50
    timmy.teleport(-screen.window_width() / 2 + 20, y_increase)

timmy.hideturtle()

turtle.exitonclick()
