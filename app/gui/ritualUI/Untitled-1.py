

requests = ["update my account balance to 200 cash",
"create a new transactino for a miscellanious purchase, $200.",
 "edit last months rend transaction, so it refelects the most recent revisions0",
"display all expenses that are not currently being allocated",
"I need to enter a new depost received some cash, not an income - 200",
"I need to upbdate my checking account balance to 25.00",
"can you create a grocery transactons purchase $240.35"]


h = "paid rent yesterday."


counts = {}

def tokenize(phrase:str):
    parts = []
    last = len(phrase)
    start = 0
    for i, c in enumerate(phrase.lower()):
        stop = 0
        if c == ' ':
            stop = i 
            w = phrase[start:stop]
            parts.append(w)
            start = stop +1
        if i == last -1:
            w = phrase[start:last]
            parts.append(w)
    return parts

for phrase in requests:
    tokens = tokenize(phrase)
    for word in tokens:
        if word not in counts:
            counts[word] = 1
        else:
            counts[word] +=1

print(counts)