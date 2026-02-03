def sum_num(n):
    if n <=0: #base case
        return 0
    return n + sum_num(n - 2) #recrusive case

    print(sum_num(10))