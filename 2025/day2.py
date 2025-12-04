day2_data = "2025/day2_data.txt"

with open(day2_data, 'r') as file:
    day2_data_list = [item.strip() for item in file.read().split(',')]

answer = 0
# fake_list = ['11-22','95-115']
for id_range in day2_data_list:
# for id_range in fake_list:
    start = int(id_range.split('-')[0])
    end = int(id_range.split('-')[-1])

    for i in range(start,end+1):
        i = str(i)
        id_len = len(i)
        if id_len % 2 == 0:
            id_half_len = int(id_len / 2)
            first_half = i[0:id_half_len]
            second_half = i[id_half_len:id_len]
            if first_half == second_half:
                answer += int(i)

print(answer)