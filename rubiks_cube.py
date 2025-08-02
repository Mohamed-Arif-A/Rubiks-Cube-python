import random

class RubiksCube:
    def __init__(self):
        self.faces = {
            'U': ['W'] * 9,
            'D': ['Y'] * 9,
            'F': ['G'] * 9,
            'B': ['B'] * 9,
            'L': ['O'] * 9,
            'R': ['R'] * 9
        }

    def rotate_face_clockwise(self, face):
        old = self.faces[face]
        self.faces[face] = [
            old[6], old[3], old[0],
            old[7], old[4], old[1],
            old[8], old[5], old[2]
        ]

    def move_U(self):
        self.rotate_face_clockwise('U')
        f = self.faces
        temp = f['F'][:3]
        f['F'][:3] = f['R'][:3]
        f['R'][:3] = f['B'][:3]
        f['B'][:3] = f['L'][:3]
        f['L'][:3] = temp

    def move_D(self):
        self.rotate_face_clockwise('D')
        f = self.faces
        temp = f['F'][6:]
        f['F'][6:] = f['L'][6:]
        f['L'][6:] = f['B'][6:]
        f['B'][6:] = f['R'][6:]
        f['R'][6:] = temp

    def move_L(self):
        self.rotate_face_clockwise('L')
        f = self.faces
        temp = [f['F'][0], f['F'][3], f['F'][6]]
        f['F'][0], f['F'][3], f['F'][6] = f['D'][0], f['D'][3], f['D'][6]
        f['D'][0], f['D'][3], f['D'][6] = f['B'][8], f['B'][5], f['B'][2]
        f['B'][8], f['B'][5], f['B'][2] = f['U'][0], f['U'][3], f['U'][6]
        f['U'][0], f['U'][3], f['U'][6] = temp

    def move_R(self):
        self.rotate_face_clockwise('R')
        f = self.faces
        temp = [f['F'][2], f['F'][5], f['F'][8]]
        f['F'][2], f['F'][5], f['F'][8] = f['U'][2], f['U'][5], f['U'][8]
        f['U'][2], f['U'][5], f['U'][8] = f['B'][6], f['B'][3], f['B'][0]
        f['B'][6], f['B'][3], f['B'][0] = f['D'][2], f['D'][5], f['D'][8]
        f['D'][2], f['D'][5], f['D'][8] = temp

    def move_F(self):
        self.rotate_face_clockwise('F')
        f = self.faces
        temp = [f['U'][6], f['U'][7], f['U'][8]]
        f['U'][6], f['U'][7], f['U'][8] = f['L'][8], f['L'][5], f['L'][2]
        f['L'][8], f['L'][5], f['L'][2] = f['D'][2], f['D'][1], f['D'][0]
        f['D'][2], f['D'][1], f['D'][0] = f['R'][0], f['R'][3], f['R'][6]
        f['R'][0], f['R'][3], f['R'][6] = temp

    def move_B(self):
        self.rotate_face_clockwise('B')
        f = self.faces
        temp = [f['U'][0], f['U'][1], f['U'][2]]
        f['U'][0], f['U'][1], f['U'][2] = f['R'][2], f['R'][5], f['R'][8]
        f['R'][2], f['R'][5], f['R'][8] = f['D'][8], f['D'][7], f['D'][6]
        f['D'][8], f['D'][7], f['D'][6] = f['L'][6], f['L'][3], f['L'][0]
        f['L'][6], f['L'][3], f['L'][0] = temp

    def apply_move(self, move):
        if move == 'U':
            self.move_U()
        elif move == 'D':
            self.move_D()
        elif move == 'L':
            self.move_L()
        elif move == 'R':
            self.move_R()
        elif move == 'F':
            self.move_F()
        elif move == 'B':
            self.move_B()
        elif move == "U'":
            self.move_U(); self.move_U(); self.move_U()
        elif move == "D'":
            self.move_D(); self.move_D(); self.move_D()
        elif move == "L'":
            self.move_L(); self.move_L(); self.move_L()
        elif move == "R'":
            self.move_R(); self.move_R(); self.move_R()
        elif move == "F'":
            self.move_F(); self.move_F(); self.move_F()
        elif move == "B'":
            self.move_B(); self.move_B(); self.move_B()

    def scramble(self, moves=10):
        self.scramble_sequence = []
        all_moves = ['U', 'D', 'L', 'R', 'F', 'B']
        for _ in range(moves):
            move = random.choice(all_moves)
            self.scramble_sequence.append(move)
            self.apply_move(move)
        return self.scramble_sequence

    def reverse_scramble(self):
        reverse_moves = []
        for move in reversed(self.scramble_sequence):
            if "'" in move:
                reverse_moves.append(move[0])
            else:
                reverse_moves.append(move + "'")
        print("Reverse solve sequence:", reverse_moves)
        for move in reverse_moves:
            self.apply_move(move)

    def display(self):
        
        f = self.faces
        print("    ", f['U'][:3])
        print("    ", f['U'][3:6])
        print("    ", f['U'][6:])
        for i in range(3):
            row = f['L'][i*3:(i+1)*3] + f['F'][i*3:(i+1)*3] + f['R'][i*3:(i+1)*3] + f['B'][i*3:(i+1)*3]
            print(row)
        print("    ", f['D'][:3])
        print("    ", f['D'][3:6])
        print("    ", f['D'][6:])
