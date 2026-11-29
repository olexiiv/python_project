# slang = {"кринж": "соромно", "рофл": "жарт", "імба": "дуже круто"}
# for word, translation in slang.items():
#     print(f"слово: {word}, пояснення: {translation}")

# print(slang.keys())
# print(slang.values())
# print(slang.items())

# scores = {"Макс": 1207, "Соня": 340, "Артем": 94, "Ірина": 450, "Олег": 1209}
# for name, score in scores.items():
#     print(f"Гравець: {name}, очки: {score}")

# total_score = sum(scores.values())
# print(f"Загальна кількість очок: {total_score}")
# print(f"Максимальна кількість очок: {max(scores.values())}")
# print(f"Мінімальна кількість очок: {min(scores.values())}")
# print(f"Середня кількість очок: {total_score / len(scores)}")

# best_player = max(scores, key=scores.get)
# print(f"Гравець з найбільшою кількістю очок: {best_player} ({scores[best_player]} очок)")

# votes = ["Minecraft", "Fortnite", "Minecraft", "Roblox", "Minecraft", "Fortnite"]

# vote_count = {}
# for game in votes:
#   vote_count[game] = vote_count.get(game, 0) + 1
# print(vote_count)

# text = "мама мила раму"
# letters = {}
# for letter in text:
#   letters[letter] = letters.get(letter, 0) + 1
# print(letters)
# for letter, count in letters.items():
#   print(f"{letter}: {'#' * count}")


chat = [
    {"author": "Макс", "text": "Хто йде на футбол?"},
    {"author": "Соня", "text": "Я! О котрій?"},
    {"author": "Макс", "text": "О п'ятій біля школи"},
]

for msg in chat:
  print(f"{msg['author']}: {msg['text']}")