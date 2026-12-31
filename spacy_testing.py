import re
import nltk
import spacy


_nlp = spacy.load("en_core_web_lg")
# LINKING_VERBS = {"seem", "become", "look", "feel", "sound", "taste", "appear", "remain", "stay"}
# BE_VERBS = {"be", "am", "is", "are", "was", "were", "been", "being"}
# def identify_be(doc: object, root:object, aux:list, index: int):
#     found = False
#     subject = None
#     clause = []
#     conjunction = None
#     parts = []
#     found = True if root.text.strip().lower() in BE_VERBS else False
#     print(f"The currnet found state is {found}")
#     print(f"Root index: {index} - Root: {root}")
#     print(f"the current auxillaries are {aux}")

#     for word in doc:
#         if word.dep_ == "cc" and word.head.text == root.text:
#             conjunction = word
#             print(f"the word {word.text} is a clause conjunctions associated with {word.head.text}")
#             for w in doc:
#                 if w.dep_ == "conj" and w.head.text == root.text:
#                     subject = next(
#                         (child for child in w.children if child.dep_ == "nsubj"),
#                         None
#                         )
#                     print(f"subject should be 'they'  {subject}")
#                     clause.append(w)
#             if not subject and root.children :
#                 for child in root.children:
#                     subject = child if (child.dep_ == "nsubj" and child.head.text == root.text) else None
#                     print(f"the subject found is {subject.text if subject else "None"}")
#                     break
#     if subject and clause:
#         boundaries = []
#         first_boundary = min(clause[0].i, conjunction.i)
#         if len(clause) > 1:
#             boundaries.append(clauses.i for clauses in clause if clause.index > 0)
#             # for clauses in range(clause[1], len(clause))
#         for idx, conj in enumerate(clause):

#             end = conjunction[idx + 1].i if idx + 1 < len(clause) else len(doc)
#             segment_text = doc[conj.i:end].text
#             parts.append(" ".join([subject.text, segment_text]) if subject else segment_text)

#     print(parts)
    # conj_verb = next((w for w in doc if w.dep_ == "conj" and w.head.text == root.text), None)
    # cc_token = next((w for w in doc if w.dep_ == "cc" and w.head.text == root.text), None)

    # if conj_verb and cc_token:
    #     own_subject = next((c for c in conj_verb.children if c.dep_ == "nsubj"), None)
        
    #     if own_subject:
    #         # distinct subjects already present — just split, nothing to reuse
    #         parts.append(doc[:cc_token.i].text)
    #         parts.append(doc[conj_verb.i - 1:].text)  # start from conj_verb's own subject
    #     else:
    #         # shared subject — reuse root's subject
    #         root_subject = next((c for c in root.children if c.dep_ == "nsubj"), None)
    #         parts.append(doc[:cc_token.i].text)
    #         if root_subject:
    #             parts.append(" ".join([root_subject.text, doc[conj_verb.i:].text]))
        # parts.append(doc[:conjunction.i].text)
        # for i, conj in enumerate(conjunction):
        #     length = len(conjunction) 
        #     parts.append(" ".join([subject.text, doc[clause.i: conj.i].text]))

    # elif subject:
    #     parts.append(doc[subject.i:word.i - 1].text) 
    #     parts.append(" ".join([subject.text, doc[word.i:].text]))
    # print(f"parts found:  {parts}")
    # for i, word in enumerate(doc, start = 0):
    #     if word.dep_ == "nsubj" and word.head.dep == "ROOT":
    #         pass


    # aux_before_verb = [aux[i] for i, a in enumerate(aux) if a.i < index if index]
    # print(f"the current auxillaries before the verb are {aux_before_verb}")

    # if aux_before_verb and root.text not in BE_VERBS :
    #     print(f"Both conditions are true for auxillary check")
 
    #     matches = [
    #     a for a in doc 
    #     if (dep := a.dep_) in ["aux", "auxpass"] and (head := a.head.text) == root.text
    # ]
    #     print(f"auxillary word found connected to {matches}")
    #     found = True
    # return found

text ="I believe he actually knows about how completely amazing this is."
text1 = ["He was super emotional during that show. I've never seen such an incredibly powerful performance in my life, and I've been to a lot of concerts."]


print(text)
for item in text1:
    print(item)


for text in text1:
    text_doc = _nlp(text)
    for word in text_doc:
        if word.children:
            for w in word.children:
                print(f"Children : {w.text} -- child dep :  {w.dep_} child head {w.head}  child lemma:  {w.lemma_}")
                print(f"part of speech : {w.pos_}")
        print(f"Word {word.i}:  {word} -- Dependency :  {word.dep_} -- Word Head :  {word.head}  lema: {word.lemma_}")
        print(f"part of speech : {word.pos_}")
# root = None
# auxillaries = [token for token in text_doc if token.dep_ in ["aux", "auxpass"]]
# print(auxillaries)
# for w in text_doc:
#     if w.dep_ == "ROOT":
#         print(f"foun root:  {w.text}  index:  {w.i if root else "None"}")
#         root = w

