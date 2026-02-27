import turtle

# Setup layar
screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(3)

# Function menggambar persegi panjang (merah)
def persegi_panjang(panjang, lebar):
    t.fillcolor("red")
    t.begin_fill()
    for i in range(2):
        t.forward(panjang)
        t.left(90)
        t.forward(lebar)
        t.left(90)
    t.end_fill()

# Function menggambar segitiga (kuning)
def segitiga(sisi):
    t.fillcolor("yellow")
    t.begin_fill()
    for i in range(3):
        t.forward(sisi)
        t.left(120)
    t.end_fill()

# Function menggambar trapesium (hijau)
def trapesium(a, b, tinggi):
    t.fillcolor("green")
    t.begin_fill()
    t.forward(a)
    t.left(90)
    t.forward(tinggi)
    t.left(90)
    t.forward(b)
    t.left(90)
    t.forward(tinggi)
    t.left(90)
    t.end_fill()

# Function menggambar jajar genjang (biru)
def jajar_genjang(sisi, alas):
    t.fillcolor("blue")
    t.begin_fill()
    t.forward(alas)
    t.left(60)
    t.forward(sisi)
    t.left(120)
    t.forward(alas)
    t.left(60)
    t.forward(sisi)
    t.end_fill()

# Function menggambar segilima (ungu)
def segilima(sisi):
    t.fillcolor("purple")
    t.begin_fill()
    for i in range(5):
        t.forward(sisi)
        t.left(72)
    t.end_fill()

# Menggambar bangun satu per satu dengan posisi berbeda
t.penup()
t.goto(-300, 0)
t.pendown()
persegi_panjang(120, 60)

t.penup()
t.goto(-100, 0)
t.pendown()
segitiga(100)

t.penup()
t.goto(100, 0)
t.pendown()
trapesium(120, 80, 60)

t.penup()
t.goto(-200, -200)
t.pendown()
jajar_genjang(80, 120)

t.penup()
t.goto(100, -200)
t.pendown()
segilima(80)

turtle.done()