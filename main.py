import os

TEXT = "AI stocks, and it isn't close: they print earnings every quarter, while Bitcoin's one trick, scarcity, is already priced in."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
