day1_data = "2025/day1_data.txt"

with open(day1_data, 'r') as file:
    day1_data_list = [line.rstrip() for line in file]

start = 50
current = 50
min = 0
max = 99

# combos = ["L68","L30"]

zeros = 0
for combo in day1_data_list:
    direction = combo[0]
    num_moves = int(combo[1:len(combo)])
    
    # if direction == 'R':
    #     for i in range(0,num_moves):
    #         current += 1
    #     while current <= max:
    #         # current += num_moves
    #         continue
    #     else:
    #         current = min
    # elif direction == 'L':
    #     for i in range(0,num_moves):
    #         current -= 1
    #     while current >= min:
    #         # current -= num_moves
    #         continue
    #     else:
    #         current = max

    for i in range(0,num_moves):
        if direction == 'R':
            current += 1
            if current <= max:
                continue
            else:
                current = min
        if direction == 'L':
            current -= 1
            if current >= min:
                continue
            else:
                current = max
    
    if current == 0:
        zeros += 1

print(zeros)