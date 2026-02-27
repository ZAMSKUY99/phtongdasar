import turtle

# Setup layar
screen = turtle.Screen()
screen.bgcolor("white")
screen.title("Logo SMK Prestasi Prima")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# ======================
# FUNCTION DASAR
# ======================

def perisai(lebar, tinggi, warna):
    t.fillcolor(warna)
    t.begin_fill()
    t.forward(lebar)
    t.right(90)
    t.forward(tinggi * 0.6)
    t.right(45)
    t.forward(lebar * 0.7)
    t.right(90)
    t.forward(lebar * 0.7)
    t.right(45)
    t.forward(tinggi * 0.6)
    t.right(90)
    t.end_fill()

def lingkaran(radius, warna):
    t.fillcolor(warna)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

def tulisan(teks, ukuran):
    t.write(teks, align="center", font=("Arial", ukuran, "bold"))

# ======================
# GAMBAR LOGO
# ======================

# Posisi awal
t.penup()
t.goto(-150, 200)
t.setheading(0)
t.pendown()

# Perisai luar (biru tua)
perisai(300, 400, "#003366")

# Perisai dalam (kuning)
t.penup()
t.goto(-130, 170)
t.setheading(0)
t.pendown()
perisai(260, 350, "gold")

# Lingkaran tengah (biru)
t.penup()
t.goto(0, 50)
t.setheading(0)
t.pendown()
lingkaran(80, "#003366")

# Tulisan atas
t.penup()
t.goto(0, 220)
t.pendown()
tulisan("SMK", 24)

# Tulisan tengah
t.penup()
t.goto(0, -120)
t.pendown()
tulisan("PRESTASI PRIMA", 18)

turtle.done()