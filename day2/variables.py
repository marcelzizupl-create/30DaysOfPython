#Day 2: 30 Days of python programming
first_name = "Marcel" 
last_name = "Bakal"
full_name = "Marcel Bakal"
country = "Polska"
city = "Białystok"
age = 16
year = 2026
is_married = False
is_true = True
is_light_on = True
x, y, z, = 1, 2, 3

print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))

print(len(first_name))

print(len(first_name) == len(last_name))

num_one = 5 
num_two = 4

total = num_one + num_two
diff = num_one - num_two
product = num_one * num_two
division = num_one / num_two
remainder = num_two % num_one
exp = num_one ** num_two
floor_division = num_one // num_two

radius = 30 
pi = 3.14159
area_of_circle = pi * (radius ** 2)
circum_of_circle = 2 * pi * radius

user_radius = float(input("Podaj promień koła: "))
user_area = pi * (user_radius ** 2)
print("Pole kola z inputu:", user_area)

first_name = input("Podaj imie: ")
last_name = input("Podaj nazwisko: ")
country = input("Podaj kraj: ")
age = int(input("Podaj wiek: "))

help('keywords')