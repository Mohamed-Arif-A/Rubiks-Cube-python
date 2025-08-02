import tkinter as tk
from rubiks_cube import RubiksCube

FACE_COLORS = {
    'W': 'white',
    'Y': 'yellow',
    'G': 'green',
    'B': 'blue',
    'O': 'orange',
    'R': 'red'
}

# Create RubiksCube instance
cube = RubiksCube()

def draw_face(canvas, face_key, start_x, start_y):
    face = cube.faces[face_key]
    for i in range(3):
        for j in range(3):
            color = FACE_COLORS[face[i * 3 + j]]
            canvas.create_rectangle(
                start_x + j * 30, start_y + i * 30,
                start_x + (j + 1) * 30, start_y + (i + 1) * 30,
                fill=color, outline="black"
            )

def draw_labels():
    canvas.create_text(195, 20, text="U", font=("Arial", 14, "bold"))
    canvas.create_text(45, 110, text="L", font=("Arial", 14, "bold"))
    canvas.create_text(135, 110, text="F", font=("Arial", 14, "bold"))
    canvas.create_text(225, 110, text="R", font=("Arial", 14, "bold"))
    canvas.create_text(315, 110, text="B", font=("Arial", 14, "bold"))
    canvas.create_text(195, 300, text="D", font=("Arial", 14, "bold"))

def draw_cube():
    canvas.delete("all")
    draw_face(canvas, 'U', 180, 30)
    draw_face(canvas, 'L', 30, 120)
    draw_face(canvas, 'F', 120, 120)
    draw_face(canvas, 'R', 210, 120)
    draw_face(canvas, 'B', 300, 120)
    draw_face(canvas, 'D', 180, 210)
    draw_labels()

def move_face(face):
    cube.apply_move(face)
    draw_cube()
    status_label.config(text=f"Move {face} applied.")

def scramble_cube():
    cube.scramble(10)
    draw_cube()
    status_label.config(text="Cube scrambled!")

def reset_cube():
    global cube
    cube = RubiksCube()
    draw_cube()
    status_label.config(text="Cube reset.")

def reverse_scramble():
    cube.reverse_scramble()
    draw_cube()
    status_label.config(text="Reverse scramble applied.")


root = tk.Tk()
root.title("Rubik's Cube Visualizer")
root.geometry("500x650")

canvas = tk.Canvas(root, width=500, height=400)
canvas.pack()

status_label = tk.Label(root, text="", font=("Arial", 12))
status_label.pack()

move_frame = tk.Frame(root)
move_frame.pack(pady=10)

tk.Button(move_frame, text="U", width=4, command=lambda: move_face('U')).grid(row=0, column=0, padx=2)
tk.Button(move_frame, text="D", width=4, command=lambda: move_face('D')).grid(row=0, column=1, padx=2)
tk.Button(move_frame, text="L", width=4, command=lambda: move_face('L')).grid(row=0, column=2, padx=2)
tk.Button(move_frame, text="R", width=4, command=lambda: move_face('R')).grid(row=0, column=3, padx=2)
tk.Button(move_frame, text="F", width=4, command=lambda: move_face('F')).grid(row=0, column=4, padx=2)
tk.Button(move_frame, text="B", width=4, command=lambda: move_face('B')).grid(row=0, column=5, padx=2)

# Scramble and Reset buttons
scramble_button = tk.Button(root, text="Scramble Cube", command=scramble_cube)
scramble_button.pack(pady=5)

reset_button = tk.Button(root, text="Reset Cube", command=reset_cube)
reset_button.pack(pady=5)

reverse_button = tk.Button(root, text="Reverse Solve", command=reverse_scramble)
reverse_button.pack(pady=5)


draw_cube()

root.mainloop()
