def max_product_pair(number):
    if len(number) < 2:
        return "Empty list"
    
    best_pair = None
    best_product = None
    for i in range(len(number)):
        for j in range(i + 1, len(number)):
            pikachu = min(number[i], number[j])
            gradon = max(number[i],number[j])
            product = pikachu * gradon

            if (best_product is None or \
                product > best_product or \
                (product == best_product and (pikachu, gradon) < best_pair)):
               best_product = product
               best_pair = (pikachu, gradon) #tuple

    return best_pair

try:
    print(max_product_pair([1,5,-5,-1]))
except EOFError:
    pass