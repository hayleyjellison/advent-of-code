day2_data = "2025/day2_data.txt"

with open(day2_data, 'r') as file:
    day2_data_list = [item.strip() for item in file.read().split(',')]

answer = 0
fake_list = ['11-22','95-115','998-1012','1188511880-1188511890','222220-222224','1698522-1698528','446443-446449','38593856-38593862','565653-565659','824824821-824824827','2121212118-2121212124']
for id_range in day2_data_list:
# for id_range in fake_list:
    start = int(id_range.split('-')[0])
    end = int(id_range.split('-')[-1])

    for i in range(start,end+1):
        i = str(i)
        id_len = len(i)
        for j in range(1,id_len+1):
            if id_len % j == 0:
                broken_up_id = [i[0+k:j+k] for k in range(0, id_len, j)]
                if len(broken_up_id) > 1:
                    if len(set(broken_up_id)) == 1:
                        answer += int(i)
                        break
print(answer)