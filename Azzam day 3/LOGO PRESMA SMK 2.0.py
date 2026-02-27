import turtle

# Setup layar
screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(0)

# ======================
# FUNCTION LINGKARAN
# ======================
def buat_lingkaran(radius, warna, x=0, y=0):
    t.penup()
    t.goto(x, y - radius)
    t.pendown()
    t.color(warna)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# ======================
# FUNCTION TEKS MELINGKAR
# ======================
def teks_melingkar(teks, radius):
    t.penup()
    t.goto(0, 0)
    t.setheading(90)
    t.forward(radius)
    t.setheading(180)
    t.forward(len(teks) * 4)
    t.setheading(0)
    
    for huruf in teks:
        t.write(huruf, align="center", font=("Arial", 10, "bold"))
        t.forward(12)

# ======================
# FUNCTION BINTANG
# ======================
def bintang(x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color("black")
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()

# ======================
# FUNCTION TANGAN (SIMBOL)
# ======================
def tangan():
    t.penup()
    t.goto(-20, -60)
    t.pendown()
    t.color("red")
    t.begin_fill()
    
    # Telapak
    for _ in range(2):
        t.forward(40)
        t.left(90)
        t.forward(80)
        t.left(90)
    
    # Jari telunjuk
    t.goto(-5, 20)
    t.setheading(90)
    t.forward(60)
    t.right(90)
    t.forward(20)
    t.right(90)
    t.forward(60)
    
    t.end_fill()

# ======================
# GAMBAR LOGO
# ======================

# Lingkaran luar putih
buat_lingkaran(150, "white")

# Outline hitam
t.penup()
t.goto(0, -150)
t.pendown()
t.pensize(5)
t.color("black")
t.circle(150)

# Lingkaran biru tengah
buat_lingkaran(120, "#243B6B")

# Bintang kiri dan kanan
bintang(-110, 0, 20)
bintang(90, 0, 20)

# Tangan merah
tangan()

# Teks atas dan bawah
t.penup()
t.goto(0, 130)
t.color("black")
t.write("SEKOLAH MENENGAH KEJURUAN", align="center", font=("Arial", 10, "bold"))

t.penup()
t.goto(0, -135)
t.write("PRESTASI PRIMA", align="center", font=("Arial", 12, "bold"))

t.hideturtle()
turtle.done()