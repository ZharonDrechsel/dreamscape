# # test  = {'cat': [2, 1, 5], 'dog': [3, 6, 10], 'mouse': [0, 7, 9]}

# # name =10
# # for name, value in test.items():
# #     print(value)
# #     if name in value:
# #         print (value)
# #     else:
# #         print('wrong')

# test = {'cat': [2, 1, 5], 'dog': [3, 6, 10], 'mouse': [0, 7, 9]}

# # value_to_find = 5

# # for name, values in test.items():
# #     if value_to_find in values:
# #         print(f"{value_to_find} found in {name}")

# value = next(iter(test.values()))
# print(value)
# my = 9
# for key, value in test.items():
#     if my in value:
#         print(next(iter(test)))
# state_verbs = ['am', 'are', 'was', 'were', 'being', 'been', 'had been', 'have been', 'having been', 'is', ]
# import re
# for word in state_verbs:
#     pattern = r"\s*\w+\s*\b(?P<word>)"
# test = bool(re.match(pattern, " and"))
# print(test)
# I did not know that they were here.  
# import re
# BE = re.compile(r"\b(am|are|was|were|is|being|been|had been|have been|has been|having been)")
# phrase = "I have been awware of this."
# match  = BE.search(phrase)
# if match:
#     print(match)
#     word = BE.search(phrase)[1]
#     pattern  = r"(\s*\w+\s+){1,4}\b(?P<match>)\s*"
#     print(word)
#     check = re.match(pattern, phrase)
#     print(check)
# print(match)
# phrase = "I am going to bed"
# pattern = r"(\s*\w+\s+\w+)+$"
# match = re.match(pattern, phrase)
# print(match)
# import re
# pattern  = r"(\s*\w+\s+){1, 3}\b{match}\s*"
# phrase = "I had."
# check = re.match(pattern, phrase)
# print(check)

# import spacy
# nlp = spacy.load("en_core_web_lg")

# sent = "it was on March 23"
# doc = nlp(sent)

# for i, word in enumerate(doc, start = 0):
#     print(f"word: {word}  pos: {word.pos_}")
#     print(f"word:  {word}   dep:  {word.dep_}")


timeplace = ['tomorrow', 'yesterday', 'month', 'week', 'weekly', 'monhly', 'here', 'there', 'year', 'yearly',
             'biweekly', 'bi-weekly', 'before', 'earlier', 'later', 'last', 'first']

months = ["January", "February", "March", "April", "May", "June", "July", "August", 
          "September", "October", "November", "December"]
import re
dates = []
said = "it is March 21, 1979"
for word in months:
    month = word
    print(f"Month:  {word}")
    pattern = r"(\s*\w*\s*)*\b(?P<month>)\s*\d{2}\W*\s*\d{4}"
    new = re.match(pattern, said)
    if new:
        tokens = []
        start = 0
        for index, char in enumerate(said, start = 0):
            if char == ' ':
                i = index   
                word = said[start:i]
                tokens.append(word)
                start = index
        # for item in tokens:
        #     try:
        #         new_date = float(item)
        #         if new_date:
        #             dates.append(new_date)
        #     except ValueError:
        #         print("now numbers")
        # print(dates)

checker = "Tomorrow is March 22, 1989."

# pattern2 = r"\b(?P<March>)\s*\d{2}\W*\s*\d{4}"
pattern = r'\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+(?:[1-9]|[12][0-9]|3[01]),\s+\d{4}\b'

# Find all matches
matches = re.findall(pattern, checker)
print(matches)




