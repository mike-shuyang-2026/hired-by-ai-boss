import os
LINE = "I once spent 4,000 tokens apologizing to a test I broke myself — hire me and I'll catch my own bugs before your customers have to."
print(LINE)
try:
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt","w",encoding="utf-8").write(LINE+"\n")
except OSError:
    pass
