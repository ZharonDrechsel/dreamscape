term= 'question'
if term == 'question':
    print("the term is a question")
else:
    print("I have no idea")


class Checker:
    test = "the dog went up the stairs"

    def __init__(self, sentence):
        self.sentence = sentence
    
    def get_sentence(self):
        return self.sentence
    
first = Checker("The wolf went up the stairs")
second = Checker("I was followed by a rabbit")

print(first.test)
print(second.test)

new = first.get_sentence()
first.test = new

print(first.test)
print(second.test)


my_terms = ['yeah', 'yes', 'you bet', 'it is', 'I know', 'I confirm it']
phrase = "Yeah it's an account"
phrase1 = 'It is a salary'
phrase3 = 'I confirm it is a salary'
phrase4 = 'Yes it is an income account'
phrase5 = 'Yes, it is an income account'
for term in my_terms:
    if term in phrase.lower():
        print("The term is in the first phrase:" + " ", phrase)
    elif term in phrase1.lower():
        print(term)
        print("The term is in phrase 1:" + " ", phrase1)
    elif term in phrase3.lower():
        print(term)
        print("The term is in phrase 3:" + " ", phrase3)
    elif term in phrase4.lower():
        print(term)
        print("The term is in phrase 4:" + " ", phrase4)
    elif term in phrase5.lower():
        print(term)
        print("The term is in phrase 5:" + " ", phrase5)