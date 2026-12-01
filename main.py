def min_and_max(list):
    max = list[0]
    min = list [0]
    for i in range(len(list)):
        if list[i] > max:
            max = list[i]
        if list[i] < min:
            min = list[i]
    return (min, max)
