# Банер

def border(width, symbol):
    print(symbol * width)

def banner(text, symbol):
    border(len(text)+8, symbol)
    print(f"{symbol}{" " * (len(text)+6)}{symbol}")
    print(f"{symbol}   {text}   {symbol}")
    print(f"{symbol}{" " * (len(text)+6)}{symbol}")
    border(len(text)+8, symbol)

banner("text", "&")

banner("Привіт! Це банер!", "*")

banner("БАНЕР", "#")
banner("GAME OVER", "~")

x = banner("GAME OVER", "%")
print(x)