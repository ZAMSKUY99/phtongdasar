import turtle
import math

screen = turtle.Screen()
screen.setup(800,800)
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# =========================
# FUNCTION LINGKARAN
# =========================
def lingkaran(radius, fill, outline="black", pensize=1):
    t.pensize(pensize)
    t.color(outline, fill)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# =========================
# OUTER CIRCLE PUTIH + HITAM
# =========================
t.penup()
t.goto(0,-300)
t.pendown()
lingkaran(300,"white","black",12)

# =========================
# INNER BLUE CIRCLE
# =========================
t.penup()
t.goto(0,-230)
t.pendown()
lingkaran(230,"#243B6B","#243B6B",1)

# =========================
# FUNCTION TEXT MELINGKAR
# =========================
def teks_melingkar(teks, radius, posisi="atas"):
    t.penup()
    t.goto(0,0)
    t.setheading(90)
    t.forward(radius)
    
    if posisi == "atas":
        t.setheading(180)
        t.forward(len(teks)*7)
        t.setheading(0)
    else:
        t.setheading(0)
        t.forward(len(teks)*7)
        t.setheading(180)
    
    for huruf in teks:
        t.write(huruf, align="center", font=("Arial", 14, "bold"))
        t.forward(14)

# =========================
# TEKS ATAS & BAWAH
# =========================
t.color("black")
teks_melingkar("SEKOLAH MENENGAH KEJURUAN", 270, "atas")

t.penup()
t.goto(0,-270)
t.setheading(0)
t.write("PRESTASI PRIMA", align="center", font=("Arial", 18, "bold"))

# =========================
# FUNCTION BINTANG
# =========================
def bintang(x,y,size):
    t.penup()
    t.goto(x,y)
    t.pendown()
    t.color("black")
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()

bintang(-210,0,40)
bintang(170,0,40)

# =========================
# FUNCTION TANGAN PRESISI
# =========================
def tangan():
    t.penup()
    t.goto(-40,-120)
    t.pendown()
    
    # Outline putih
    t.pensize(20)
    t.color("white")
    t.begin_fill()
    for _ in range(2):
        t.forward(80)
        t.left(90)
        t.forward(200)
        t.left(90)
    t.end_fill()
    
    # Isi merah
    t.pensize(10)
    t.color("red")
    t.begin_fill()
    for _ in range(2):
        t.forward(80)
        t.left(90)
        t.forward(200)
        t.left(90)
    t.end_fill()

tangan()

# =========================
# LINGKARAN ATAS JARI
# =========================
t.penup()
t.goto(0,120)
t.pendown()
t.pensize(10)
lingkaran(30,"white","black",8)

turtle.done()