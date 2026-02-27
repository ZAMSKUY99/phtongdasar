import tkinter as tk 
root = tk.Tk()
label1 = tk.Label1(root, text="Label 1")
label2 = tk.Label2(root, text="Label 2")
label3 = tk.Label(root, text="Label 3")

label1.grind(row=0, column=0)
label2.grind(row=0, column=1)
label3.grind(row=1, column=0, columnspan=2)
root.mainloop() 