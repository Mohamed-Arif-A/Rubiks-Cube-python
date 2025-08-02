from rubiks_cube import RubiksCube

cube = RubiksCube()

print("Solved state:")
cube.display()

print("\nScrambling...")
scramble_seq = cube.scramble(10)
print("Scramble sequence:", scramble_seq)

print("\nAfter scramble:")
cube.display()

print("\nReversing scramble...")
cube.reverse_scramble()

print("\nCube after reverse:")
cube.display()
