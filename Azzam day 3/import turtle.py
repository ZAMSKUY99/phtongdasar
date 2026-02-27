import turtle

# Setup layar
screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(5)

# Function membuat lingkaran logo
def lingkaran_logo(radius, color):
    t.penup()
    t.goto(0, -radius)
    t.pendown()
    t.color(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# Function membuat buku terbuka
def buku():
    t.penup()
    t.goto(-60, 0)
    t.pendown()
    t.color("white")
    t.begin_fill()
    
    # Halaman kiri
    t.goto(0, 40)
    t.goto(60, 0)
    t.goto(0, -40)
    t.goto(-60, 0)
    
    t.end_fill()

# Function menulis teks
def tulis_teks():
    t.penup()
    t.goto(0, -120)
    t.color("black")
    t.write("SMK PRESTASI PRIMA", align="center", font=("Arial", 14, "bold"))

# Memanggil function
lingkaran_logo(120, "blue")
buku()
tulis_teks()

t.hideturtle()
turtle.done()