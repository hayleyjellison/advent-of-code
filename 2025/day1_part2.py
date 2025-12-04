day1_data = "2025/day1_data.txt"

with open(day1_data, 'r') as file:
    day1_data_list = [line.rstrip() for line in file]

start = 50
current = 50
min = 0
max = 99

combos = ["L68","L30","R48","L5","R60","L55","L1","L99","R14","L82"]
combos = ["R1000"]
zeros = 0
for combo in day1_data_list:
# for combo in combos:
    direction = combo[0]
    num_moves = int(combo[1:len(combo)])

    for i in range(0,num_moves):
        if direction == 'R':
            current += 1
            if current <= max:
                continue
            else:
                zeros += 1
                current = min
        if direction == 'L':
            current -= 1
            if current == min:
                    zeros += 1
            if current >= min:
                continue
            else:
                current = max
    
    # if current == 0:
    #     zeros += 1

print(zeros)