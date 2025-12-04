day4_data = "2025/day4_data.txt"

with open(day4_data, 'r') as file:
    day4_data_list = [line.rstrip() for line in file]
test_data = [
    '..@@.@@@@.',
    '@@@.@.@.@@',
    '@@@@@.@.@@',
    '@.@@@@..@.',
    '@@.@@@@.@@',
    '.@@@@@@@.@',
    '.@.@.@.@@@',
    '@.@@@.@@@@',
    '.@@@@@@@@.',
    '@.@.@@@.@.'
]

import pandas as pd
# df = pd.DataFrame([list(s) for s in test_data])
df = pd.DataFrame([list(s) for s in day4_data_list])
n_rows,n_cols = df.shape


num_accessible_rolls = 0
i = 0
while i < n_rows:
    for r in range(0, n_rows):
        for c in range(0, n_cols):
            if df.iloc[r,c] == '@':
                row_lower_range = max(0,r - 1)
                row_upper_range = min(r + 2,n_rows)
                col_lower_range = max(0,c - 1)
                col_upper_range = min(c + 2,n_cols)
                
                adj_rolls = 0
                for row_to_check in range(row_lower_range, row_upper_range):
                    for col_to_check in range(col_lower_range, col_upper_range):
                        if row_to_check != r or col_to_check != c:
                            if df.iloc[row_to_check,col_to_check] == '@':
                                adj_rolls += 1
                
                if adj_rolls < 4:
                    df.iloc[r,c] = '.'
                    num_accessible_rolls += 1
        
    i += 1

print(num_accessible_rolls)