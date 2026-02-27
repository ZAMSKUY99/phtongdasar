import turtle

# Setup layar
screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(3)

# Function menggambar lingkaran (body gitar)
def body(radius):
    t.fillcolor("#8B4513")  # Coklat kayu
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# Function menggambar lubang suara
def sound_hole(radius):
    t.fillcolor("black")
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# Function menggambar persegi panjang (leher gitar)
def persegi_panjang(panjang, lebar, warna):
    t.fillcolor(warna)
    t.begin_fill()
    for i in range(2):
        t.forward(panjang)
        t.left(90)
        t.forward(lebar)
        t.left(90)
    t.end_fill()

# Function menggambar senar
def senar(panjang, jumlah):
    jarak = 5
    for i in range(jumlah):
        t.penup()
        t.forward(i * jarak)
        t.pendown()
        t.forward(panjang)
        t.backward(panjang)
        t.penup()
        t.backward(i * jarak)

# =====================
# Menggambar Gitar
# =====================

# Body utama
t.penup()
t.goto(0, -100)
t.pendown()
body(100)

# Lubang suara
t.penup()
t.goto(0, -50)
t.pendown()
sound_hole(30)

# Leher gitar
t.penup()
t.goto(100, -20)
t.setheading(90)
t.pendown()
persegi_panjang(200, 30, "#A0522D")

# Head gitar
t.penup()
t.goto(100, 180)
t.setheading(0)
t.pendown()
persegi_panjang(60, 40, "#654321")

# Senar gitar
t.penup()
t.goto(115, -20)
t.setheading(90)
t.pendown()
senar(200, 6)

turtle.done()