def is_valid(num):
    num_str = str(num)
    if len(num_str) % 2 != 0:
        return True
    mid = len(num_str) // 2
    return num_str[:mid] != num_str[mid:]

def is_valid_pt2(num):
    num_str = str(num)
    length = len(num_str)
    for i in range(1, length // 2 + 1):
        if length % i == 0 and num_str[:i] * (length // i) == num_str:
            return False
    return True

res = 0
with open('input.txt', 'r') as file: 
    content = file.read()
    ranges = content.split(',')
    for r in ranges:
        range_split = r.split('-')
        r_start = int(range_split[0])
        r_fin = int(range_split[1])
        for num in range(r_start, r_fin+1):
            if not is_valid_pt2(num):
                #print(num)
                res += num
    print(f"Passowrd solution 2: {res}")


