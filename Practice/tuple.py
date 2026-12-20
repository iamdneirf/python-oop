def calculator(number):
    times_two = number * 2
    minus_one = number - 1
    return times_two, minus_one

print(calculator(111))
t, m = calculator(256)
print(f"t = {t}")
print(f"m = {m}")

my_tuple = (0,1,2,3,4)
my_tuple2 = 0,1,2,3,4
print(my_tuple)
print(my_tuple2)