def max_product_pair(number):
    best_pair = None
    best_product = None
    for i in range(len(number)):
        for j in range(i+1, len(number)):
            pikachu = min(number[i], number[j])
            gradon = max(number[i],number[j])
            product = pikachu * gradon

            