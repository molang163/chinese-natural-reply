def stamp(ms):
    seconds, ms = divmod(int(ms) + 1000, 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02},{ms:03}"

for n, line in enumerate(open("marks.txt", encoding="utf-8"), 1):
    a, b, text = line.strip().split(" ", 2)
    print(n, f"{stamp(a)} --> {stamp(b)}", text, "", sep="\n")
