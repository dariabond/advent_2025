import re

current_pos = 50
solution_2 = 0
pattern = re.compile((r'^([RL]?)(\d+)$'))
with open('input_1.txt', 'r') as file: 
    for line in file: 
        processed = line.strip().upper()
        match = pattern.match(processed)
        if match:
            rotation_dir = match.group(1)
            number = match.group(2)
            number_mod = int(number)

            solution_2 += number_mod//100
            diff = number_mod%100
            current_pos = (current_pos - diff) if rotation_dir == 'L' else (current_pos + diff)
            if (current_pos < 0 and current_pos + diff != 0) or current_pos > 99 or current_pos == 0:
                solution_2 += 1
            current_pos = current_pos%100

    print(f"Passowrd solution 2: {solution_2}")
        