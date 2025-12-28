import turtle

def pythagoras_tree(t, size, level):
    """Рекурсивна функція для малювання дерева Піфагора"""
    if level == 0:
        return
    
    # Зберігаємо початкову позицію та напрямок
    start_pos = t.position()
    start_heading = t.heading()
    
    # Малюємо квадрат
    for _ in range(4):
        t.forward(size)
        t.left(90)
    
    # Переходимо до верхньої сторони квадрата
    t.penup()
    t.forward(size)
    t.pendown()
    
    # Обчислюємо новий розмір
    new_size = size * 0.7071  # size / sqrt(2)
    
    # Ліва гілка
    t.left(45)
    pythagoras_tree(t, new_size, level - 1)
    
    # Повертаємось до верхньої сторони
    t.penup()
    t.goto(start_pos)
    t.setheading(start_heading)
    t.forward(size)
    t.pendown()
    
    # Права гілка
    t.right(45)
    pythagoras_tree(t, new_size, level - 1)
    
    # Повертаємось до початкової позиції
    t.penup()
    t.goto(start_pos)
    t.setheading(start_heading)
    t.pendown()

def draw_pythagoras_tree(level, size=100):
    """Малює дерево Піфагора"""
    window = turtle.Screen()
    window.setup(width=800, height=800)
    window.bgcolor("white")
    window.title("Дерево Піфагора")
    
    t = turtle.Turtle()
    t.speed(0)
    t.color("brown")
    t.penup()
    t.goto(-size/2, -300)
    t.setheading(90)
    t.pendown()
    
    pythagoras_tree(t, size, level)
    
    t.hideturtle()
    window.mainloop()

if __name__ == "__main__":
    try:
        user_input = input("Введіть рівень рекурсії: ")
        level = int(user_input)
        draw_pythagoras_tree(level)
    except ValueError:
        print("Будь ласка, введіть ціле число.")