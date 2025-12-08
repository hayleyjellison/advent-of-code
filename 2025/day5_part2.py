day5_data = "2025/day5_data.txt"

with open(day5_data, 'r') as file:
    day5_data_list = [line.strip() for line in file]

test_data = [
    '3-5',   #   5-3+1=3   ----⌍
    '10-14', # 14-10+1=5       | ⇢ 20 total with duplicates; 14 without duplicates
    '16-20', # 20-16+1=5       |
    '12-18', # 18-12+1=7   ----⌏
'',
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

# blank_item_index = test_data.index(blank_item)
# fresh_food_ranges = test_data[:blank_item_index]

import re

fresh_food_ranges = sorted(fresh_food_ranges, key=lambda s: int(re.search(r'\d+', s).group()))
fresh_food_ranges = [(int(id_range.split('-')[0]), int(id_range.split('-')[1])) for id_range in fresh_food_ranges]

merged = []
for start, end in fresh_food_ranges:
    # merged[-1][1] is the end range of the last pair of ranges in the list
    if not merged or start > merged[-1][1] + 1:
        merged.append([start, end])
    else:
        merged[-1][1] = max(merged[-1][1], end)

total_fresh_ids = 0
for range_start, range_end in merged:
    total_fresh_ids += range_end - range_start + 1

print(total_fresh_ids)