import spacy
import nltk


# sentence = "add a new income for QPS employment the salary is weekly 500.00 with direct deposit."
# two = "create an inocome source for a recurring salary company name faux international 500 biweekly"

# nlp = spacy.load("en_core_web_lg")

# doc = nlp(sentence)

# for w in doc:
#     print(f"{w.text} : {w.dep_}")

# new_doc = nlp(two)
# for v in new_doc:
#     print(f"{v.text} : {v.dep_}")


my_dict = {"name" : "Zharon" , "last" : "Drechsel" , "age" : "47"}

for i, (key, value) in enumerate(my_dict.items()):
    if value == "Drechsel":
        values = my_dict.values()
        print(values[1])
        print(values)