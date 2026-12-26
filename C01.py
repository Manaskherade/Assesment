
# values = [4,9,10,5,8,8,3,7,11,12]
# breach_runs(values,7,2) --> [(1,2), (4,5), (8,9)]



def breach_runs(values, threshold, min_length):
    runs = []
    start = None
    for i, value in enumerate(values):
        if value > threshold:
            if start is None:
                start = i
        else:
            if start is not None:
                if i - start >= min_length:
                    runs.append((start, i - 1))
                start = None
    return runs

b = breach_runs([4,9,10,5,8,8,3,7,11,12], 7, 2)
print(b)




