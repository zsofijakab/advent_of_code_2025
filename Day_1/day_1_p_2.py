commands = []

with open("input.txt", "r") as f:
    for line in f:
        line = line.strip()
        direction = line[0]
        value = int(line[1:])
        commands.append((direction, value))

dial = 50
password = 0

for direction, value in commands:

    if direction == "L":
        steps_to_0 = (dial - 0) % 100  # how many left-steps until hitting 0
    else:
        steps_to_0 = (0 - dial) % 100  # how many right-steps until hitting 0

    # number of times we hit 0:
    if steps_to_0 == 0:
        hits = (value // 100)
        # if value is multiple of 100, count the landing at 0
        if value % 100 == 0:
            hits += 1
    else:
        if value < steps_to_0:
            hits = 0     # does not reach 0
        else:
            remaining = value - steps_to_0
            hits = 1 + (remaining // 100)  # first crossing + any full loops

    password += hits

    # update dial
    if direction == "L":
        dial = (dial - value) % 100
    else:
        dial = (dial + value) % 100

print(password)
