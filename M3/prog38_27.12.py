# def xp_needed(level):
#   return level * 100

# goal = xp_needed(123)
# print(goal)

# def is_alive(hp):
#     return hp > 0

# if is_alive(50): 
#   print("Персонаж живий")

# def rank(level):
#   if level >= 10:
#     return "Легенда"
#   if level >= 5:
#     return "Ветеран"
#   return "Новачок"

# heroes_level = rank(4)
# print(heroes_level)


# def has_digit(password):
#     for ch in password:
#       if ch.isdigit():
#         return True # знайшли — одразу виходимо з функції
#     return False # цикл пройдено до кінця, цифр немає

# print(has_digit("abcksjdfhkjsdh2fkjhd"))

def drink_potion(hp):
  bonus = 20
  return hp + bonus

new_hp = drink_potion(50)
print(new_hp) # 70
#print(bonus) # NameError: name 'bonus' is not defined

bonus = 123
print(bonus) # 123
print(drink_potion(80)) # 70
print(bonus) # 123