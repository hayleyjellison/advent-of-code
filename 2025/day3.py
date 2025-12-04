day3_data = "2025/day3_data.txt"

with open(day3_data, 'r') as file:
    day3_data_list = [line.rstrip() for line in file]

fake_list = ['987654321111111','811111111111119','234234234234278','818181911112111']
total_joltage = 0
for num in day3_data_list:
# for num in fake_list:
    first_digit = num[0]
    first_digit_index = 0
    for i in range(0,len(num)-1):
        if int(num[i]) > int(first_digit):
            first_digit = num[i]
            first_digit_index = i
            
    last_digit = num[first_digit_index+1]
    for j in range(first_digit_index+1,len(num)):
        if int(num[j]) > int(last_digit):
            last_digit = num[j]
    largest_joltage = int(first_digit+last_digit)
    total_joltage += largest_joltage

print(total_joltage)