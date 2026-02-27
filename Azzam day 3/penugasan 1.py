import turtle

# Setup layar
screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(0)


# 1. Persegi Panjang
def persegi_panjang(panjang, lebar):
    for i in range(2):
        t.forward(panjang)
        t.right(90)
        t.forward(lebar)
        t.right(90)


# 2. Segitiga Sama Kaki
def segitiga(sisi):
    for i in range(3):
        t.forward(sisi)
        t.left(120)


# 3. Trapesium Sama Kaki
def trapesium(atas, bawah, tinggi):
    t.forward(bawah)
    t.left(120)
    t.forward(tinggi)
    t.left(60)
    t.forward(atas)
    t.left(60)
    t.forward(tinggi)
    t.left(120)


# 4. Jajar Genjang
def jajar_genjang(panjang, sisi_miring):
    t.forward(panjang)
    t.left(60)
    t.forward(sisi_miring)
    t.left(120)
    t.forward(panjang)
    t.left(60)
    t.forward(sisi_miring)
    t.left(120)


# 5. Belah Ketupat
def belah_ketupat(sisi):
    for i in range(2):
        t.forward(sisi)
        t.left(60)
        t.forward(sisi)
        t.left(120)


# ======================
# Membuat Pattern
# ======================

t.penup()
t.goto(-300, 100)
t.pendown()

# Pattern Persegi Panjang
for i in range(3):
    persegi_panjang(100, 50)
    t.penup()
    t.forward(150)
    t.pendown()

t.penup()
t.goto(-300, 0)
t.pendown()

# Pattern Segitiga
for i in range(3):
    segitiga(80)
    t.penup()
    t.forward(120)
    t.pendown()

t.penup()
t.goto(-300, -120)
t.pendown()

# Pattern Trapesium
for i in range(3):
    trapesium(80, 120, 60)
    t.penup()
    t.forward(160)
    t.pendown()

t.penup()
t.goto(-300, -250)
t.pendown()

# Pattern Jajar Genjang
for i in range(3):
    jajar_genjang(100, 60)
    t.penup()
    t.forward(160)
    t.pendown()

t.penup()
t.goto(-300, -380)
t.pendown()

# Pattern Belah Ketupat
for i in range(3):
    belah_ketupat(80)
    t.penup()
    t.forward(140)
    t.pendown()

turtle.done()