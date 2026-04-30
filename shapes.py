import tkinter as tk

window = tk.Tk()
window.title("My Shapes")

canvas = tk.Canvas(window, width=500, height=400, bg="white")
canvas.pack(fill="both", expand=True)

canvas.create_rectangle(50, 50, 200, 150,
    outline="blue", fill="lightblue", width=2)

canvas.create_oval(250, 50, 400, 180,
    outline="red", fill="pink", width=2)

canvas.create_line(50, 230, 450, 230,
    fill="green", width=3)

canvas.create_text(250, 360,
    text="Wilbert Masong",
    font=("Times New Roman", 18, "bold"),
    fill="black")

window.mainloop()