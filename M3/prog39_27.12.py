# Калькулятор бою — урок М3.02
import random

def damage(attack, armor):
  return max(0, attack - armor)

def is_critical(roll):
  return roll >= 18

def heal(hp, amount, max_hp):
  return min(hp + amount, max_hp) 

hero_hp = 100
boss_hp = 60

for round_num in range(1, 6):
    print(f"--- Раунд {round_num} ---")
    hit = damage(15, 5)
    if is_critical(random.randint(1, 20)):
      hit = hit * 2
      print("КРИТИЧНИЙ УДАР!")
    boss_hp = max(0, boss_hp - hit)
    print(f"Ти б'єш на {hit}. У боса {boss_hp} HP")
    if boss_hp == 0:
      break
    hero_hp = hero_hp - damage(random.randint(10, 22), 3)
    print(f"Бос відповідає. У тебе {hero_hp} HP")
    if hero_hp < 50:
      hero_hp = heal(hero_hp, 60, 100)
      print(f"Ти п'єш зілля. Тепер {hero_hp} HP")

if boss_hp == 0:
  print("ПЕРЕМОГА!")
else:
  print("Бос вистояв. Реванш!")