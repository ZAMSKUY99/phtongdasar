import turtle

# Setup layar
screen = turtle.Screen()
screen.title("Bendera Indonesia")
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(3)

# Function untuk menggambar persegi panjang
def persegi_panjang(panjang, lebar, warna):
    t.fillcolor(warna)
    t.begin_fill()
    for i in range(2):
        t.forward(panjang)
        t.right(90)
        t.forward(lebar)
        t.right(90)
    t.end_fill()

# Function untuk menggambar bendera Indonesia
def bendera_indonesia(panjang, tinggi):
    # Bagian merah (atas)
    persegi_panjang(panjang, tinggi/2, "red")
    
    # Pindah ke bawah untuk bagian putih
    t.right(90)
    t.forward(tinggi/2)
    t.left(90)
    
    # Bagian putih (bawah)
    persegi_panjang(panjang, tinggi/2, "white")

# Posisikan turtle
t.penup()
t.goto(-150, 100)
t.pendown()

# Panggil function bendera
bendera_indonesia(300, 200)

turtle.done()