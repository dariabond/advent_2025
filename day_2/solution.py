def is_valid(num):
    num_str = str(num)
    if len(num_str) % 2 != 0:
        return True
    mid = len(num_str) // 2
    return num_str[:mid] != num_str[mid:]

res = 0
with open('input.txt', 'r') as file: 
    content = file.read()
    ranges = content.split(',')
    for r in ranges:
        range_split = r.split('-')
        r_start = int(range_split[0])
        r_fin = int(range_split[1])
        for num in range(r_start, r_fin+1):
            is_v = is_valid(num)
            if not is_valid(num):
                res += num
    print(f"Passowrd solution 2: {res}")


