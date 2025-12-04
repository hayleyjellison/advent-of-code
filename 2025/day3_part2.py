from collections import defaultdict
day3_data = "2025/day3_data.txt"

with open(day3_data, 'r') as file:
    day3_data_list = [line.rstrip() for line in file]

fake_list = ['987654321111111','811111111111119','234234234234278','818181911112111']
# fake_list = ['234234234234278']
total_joltage = 0
for num in day3_data_list:
# for num in fake_list:
    joltage_list = []
    starting_index, current_index = 0, 0
    i = 0 
    ending_index = len(num)-11
    while ending_index <= len(num) and current_index < len(num):
        if current_index < ending_index:
        # current index is the index we are at while parsing through the long digit
        # after we find the right number to add to the list, 
        # we want the current index to move up one 

        # for i in range(starting index, ending index)
        # if joltage list doesn't have an element at the current 
        # ending index is 15-11 = 4
        # 234234234234278, the first 2 is added immediately, 
        # then we want to check index 1 to see if that's larger. 
        # so after adding to our list, we need to increase the current index.


            if len(joltage_list) < i + 1:
                joltage_list.append(num[current_index])
                added_index = current_index
                current_index += 1
                if added_index == ending_index - 1:
                    i += 1
                    ending_index += 1
                continue
                
            
            elif int(num[current_index]) > int(joltage_list[i]):
                # if 3 is larger than 2, replace 2 with 3 in the list
                # now need to check index 2, so increase current index 
                # once we get to index x where ending_index is 14
                joltage_list[i] = num[current_index]
                added_index = current_index
                current_index += 1
                
                if added_index == ending_index - 1:
                    
                    ending_index += 1
                    i += 1
                    continue
                
                continue
                # last time this loop happens the list will have the correct digit at index i.
                # move to next place in list, add one to i
            
            
            if current_index == ending_index - 1:
                current_index = added_index + 1
                i += 1
                ending_index += 1
                continue
            else:
                current_index += 1
                
    largest_joltage = int("".join(item for item in joltage_list))
    total_joltage += largest_joltage

print(total_joltage)