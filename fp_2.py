import turtle


def pythagoras_tree(t, order, size):
    if order == 0:
        return

    t.forward(size)

    pos = t.position()
    heading = t.heading()

    t.left(45)
    pythagoras_tree(t, order - 1, size * 0.7)

    t.penup()
    t.setposition(pos)
    t.setheading(heading)
    t.pendown()

    t.right(45)
    pythagoras_tree(t, order - 1, size * 0.7)

    t.penup()
    t.setposition(pos)
    t.setheading(heading)
    t.pendown()

    t.backward(size)


def draw_pythagoras_tree(order, size=120):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.left(90)

    t.penup()
    t.goto(0, -250)
    t.pendown()

    pythagoras_tree(t, order, size)

    turtle.done()


if __name__ == "__main__":
    order = int(input("Введіть рівень рекурсії (наприклад 1-10): "))
    draw_pythagoras_tree(order)
