day5_data = "2025/day5_data.txt"

with open(day5_data, 'r') as file:
    day5_data_list = [line.strip() for line in file]

test_data = [
    '3-5',
    '10-14',
    '16-20',
    '12-18',

    '1',
    '5',
    '8',
    '11',
    '17',
    '32',
]

blank_item = ''
blank_item_index = day5_data_list.index(blank_item)

fresh_food_ranges = day5_data_list[:blank_item_index]
available_foods = day5_data_list[blank_item_index+1:]

num_fresh_foods = 0
for food in available_foods:
    for range in fresh_food_ranges:
        range_start = range.split('-')[0]
        range_end = range.split('-')[-1]
        if int(range_start) <= int(food) <= int(range_end):
            num_fresh_foods += 1
            break

print(num_fresh_foods)