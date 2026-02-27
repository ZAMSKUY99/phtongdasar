import turtle
import math

# ================= SETUP =================
screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
turtle.tracer(False)

# ================= FUNCTION LINGKARAN =================
def circle(radius, fill_color, outline_color="black", pen_size=5):
    t.pensize(pen_size)
    t.color(outline_color, fill_color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# ================= FUNCTION TEKS MELINGKAR =================
def curved_text(text, radius, top=True):
    total_angle = 180
    angle_step = total_angle / (len(text)-1)
    
    if top:
        start_angle = 90 + total_angle/2
        direction = -1
    else:
        start_angle = -90 - total_angle/2
        direction = 1

    for i, char in enumerate(text):
        angle = start_angle + direction * i * angle_step
        x = radius * math.cos(math.radians(angle))
        y = radius * math.sin(math.radians(angle))
        t.penup()
        t.goto(x, y)
        t.setheading(angle-90 if top else angle+90)
        t.write(char, align="center", font=("Arial", 20, "bold"))

# ================= FUNCTION BINTANG =================
def star(x, y, size):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.color("black")
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()

# ================= FUNCTION TANGAN =================
def hand():

    # ---------- OUTLINE PUTIH ----------
    t.pensize(20)
    t.color("white")
    
    # Telapak
    t.penup()
    t.goto(-90, -200)
    t.pendown()
    t.begin_fill()
    for _ in range(2):
        t.forward(180)
        t.left(90)
        t.forward(170)
        t.left(90)
    t.end_fill()

    # 4 Jari Tegak
    def finger(x, height):
        t.penup()
        t.goto(x, -30)
        t.setheading(90)
        t.pendown()
        t.begin_fill()
        t.forward(height)
        t.circle(25, 180)
        t.forward(height)
        t.right(90)
        t.forward(50)
        t.end_fill()

    finger(-60, 150)
    finger(-20, 180)
    finger(20, 210)   # Telunjuk paling tinggi
    finger(60, 180)

    # Jempol membentuk huruf J
    t.penup()
    t.goto(-90, -60)
    t.setheading(270)
    t.pendown()
    t.begin_fill()
    t.circle(80, 210)
    t.left(90)
    t.forward(70)
    t.end_fill()

    # ---------- ISI MERAH ----------
    t.pensize(6)
    t.color("#E31E24")

    # Telapak merah
    t.penup()
    t.goto(-90, -200)
    t.pendown()
    t.begin_fill()
    for _ in range(2):
        t.forward(180)
        t.left(90)
        t.forward(170)
        t.left(90)
    t.end_fill()

    finger(-60, 150)
    finger(-20, 180)
    finger(20, 210)
    finger(60, 180)

    t.penup()
    t.goto(-90, -60)
    t.setheading(270)
    t.pendown()
    t.begin_fill()
    t.circle(80, 210)
    t.left(90)
    t.forward(70)
    t.end_fill()

# ================= DRAW LOGO =================

# Lingkaran luar
t.penup()
t.goto(0, -330)
t.pendown()
circle(330, "white", "black", 15)

# Lingkaran biru
t.penup()
t.goto(0, -260)
t.pendown()
circle(260, "#243B6B", "#243B6B", 1)

# Teks melingkar
t.color("black")
curved_text("SEKOLAH MENENGAH KEJURUAN", 300, True)
curved_text("PRESTASI PRIMA", 300, False)

# Bintang kiri kanan
star(-260, 0, 45)
star(215, 0, 45)

# Tangan
hand()

# Lingkaran target di ujung telunjuk
t.penup()
t.goto(20, 230)
t.pendown()
circle(40, "white", "black", 8)

turtle.update()
turtle.done()