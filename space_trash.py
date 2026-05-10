import spacy
from app.interpreter import Interpreter

phrase = "make allocation 100 weekly for groceries"
engine =  Interpreter(phrase)
parts = engine.syntax_analyzer.get_parts(phrase)
nlp = spacy.load("en_core_web_lg")

doc = nlp(phrase)

pairs = {}
for word in doc:
    pairs[word] = word.dep_

print(pairs)
sem = {"target": "allocations", "receiver": "budgeting", "role": "create"}
data = {"accoount_name": ['groceries'], 'transaction_type': [], "context": ["add"],
                            'name': [], "frequency": ["weekly"], "syntax": {"objective": None}}
data.pop('syntax')
matches = [x for x in data.values()]
print(matches)

print(data)

stop_words = {"a", "an", "the", "for", "to", "of", "and", "or", "new", "my"}
assigned = []
cleaned = []
final = []

for word in parts:
    if word not in stop_words:
        cleaned.append(word)
print(cleaned)
for word in cleaned:
    if word in sem.values() and word not in assigned:
        assigned.append(word)

    for category in matches:
        if word in category and word not in assigned:
            assigned.append(word)

    if word not in assigned:
        final.append(word)

print(final)
# stop_words = {"a", "an", "the", "for", "to", "of", "and", "or", "new", "my"}
# assigned = []
# cleaned = []
# for word in parts:
#     if word not in stop_words:
#         cleaned.append(word)