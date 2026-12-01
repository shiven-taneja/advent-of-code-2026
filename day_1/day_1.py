# Day 1: Dusty Shed 



def top_three(ids):
    num_ids = {}
    for i in range(len(ids)):
        id = ids[i]
        if id in num_ids:
            num_ids[id] += 1
        else:
            num_ids[id] = 1
    sorted_ids = sorted(num_ids, key=num_ids.get, reverse=True)
    return sorted_ids[-1], sorted_ids[-2], sorted_ids[-3]

    


if __name__ == "__main__":
    #get input and convert to str
    ids_str = open('day_1/input.txt').read().split()
    ids = [int(item) for item in ids_str]

    first, second, third = top_three(ids)
    print(first * second * third)