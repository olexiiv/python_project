chat = [
    {"author": "Макс", "text": "Хто йде на футбол?"},
    {"author": "Соня", "text": "Я! О котрій?"},
    {"author": "Макс", "text": "О п'ятій біля школи"},
    {"author": "Артем", "text": "Я запізнюсь"},
    {"author": "Соня", "text": "Як завжди"},
    {"author": "Макс", "text": "Беріть воду, спекотно"},
    {"author": "Даша", "text": "А мене не кличете?!"},
    {"author": "Соня", "text": "Кличемо, звісно!"},
    {"author": "Соня", "text": "Даша, бери м'яч"},
]
messages = {} # лічильник повідомлень кожного автора
letters = {} # лічильник літер у всьому чаті
alphabet = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
for msg in chat:
  author = msg["author"]
  messages[author] = messages.get(author, 0) + 1
  for ch in msg["text"].lower():
    if ch in alphabet:
      letters[ch] = letters.get(ch, 0) + 1

print("=== ХТО СКІЛЬКИ ПИСАВ ===")
for author, count in messages.items():
  print(f"{author}: {'█' * count} {count}")
top_author = ""
top_count = 0
for author, count in messages.items():
  if count > top_count:
    top_author = author
    top_count = count
print(f"\nЛідер чату: {top_author}, повідомлень: {top_count}")
print(f"Усього повідомлень: {sum(messages.values())}")
print(f"Учасників чату: {len(messages)}")
print("\n=== ТОП-3 ЛІТЕРИ ===")
rating = letters.copy()
for place in range(1, 4):
    best = ""
    best_count = 0
    for ch, count in rating.items():
      if count > best_count:
        best = ch
        best_count = count
    print(f"{place}. «{best}» — {best_count} разів")
    del rating[best]