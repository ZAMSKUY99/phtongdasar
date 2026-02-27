import turtle

# Setup layar
screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.left(90)          # Menghadap ke atas
t.speed(0)
t.color("green")

# Function Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Function menggambar Fibonacci Tree
def fibonacci_tree(n, length):
    if n <= 0:
        return
    
    t.forward(length)
    
    # Cabang kanan
    t.right(30)
    fibonacci_tree(n-1, length * 0.7)
    
    # Cabang kiri
    t.left(60)
    fibonacci_tree(n-2, length * 0.7)
    
    # Kembali ke posisi awal
    t.right(30)
    t.backward(length)

# Posisikan turtle di bawah
t.penup()
t.goto(0, -250)
t.pendown()

# Panggil function
fibonacci_tree(7, 100)

turtle.done()