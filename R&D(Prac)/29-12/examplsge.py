# List comprehension
cars = ["Hyundai", "BMW", "Audi", "Honda"]

# car_list=iter(cars)
car_list = [car for car in cars]
print(car_list)

# Generator expression
# car_generator = (car for car in cars)
# print(car_generator)
#
# # Get values one by one
# #iterate need only audi to print..
# for i in range(1,4):
#     #next(car_generator)
#     print(next(car_generator))  # Output: Audi

# cars = ["Hyundai", "BMW", "Audi", "Honda"]
#
# car_list = [car for car in cars]
#
# car_iterator = iter(car_list)
#
# print(next(car_iterator))  # Hyundai
# print(next(car_iterator))  # BMW
# print(next(car_iterator))  # Audi