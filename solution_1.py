import re

dial_start_pos = 50
pattern = re.compile((r'^([RL]?)(\d+)$'))
with open('input_1.txt', 'r') as file: 
    for line in file: 
        processed = line.strip().upper()
        match = pattern.match(processed)
        if match:
            rotation_dir = match.group(1)
            number = match.group(2)
            number_mod = int(number)%99
            print(f"'{processed}' -> Dir: '{rotation_dir}', Numbers: {number_mod}")
            
        