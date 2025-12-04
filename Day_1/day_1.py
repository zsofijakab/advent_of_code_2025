commands = []

with open("input.txt", "r") as f:
    for line in f:
        line = line.strip()
        direction = line[0]      # 'L' or 'R'
        value = int(line[1:])    # the number
        commands.append((direction, value))

dial = 50

password = 0

for command in commands:
    print(command)
    if command[0] == "L":
        dial = (dial-command[1])%100
    else:
        dial = (dial+command[1])%100
    if dial ==0:
        password+=1

    print(dial)
    print(password)

print(password)
