import re
import nltk
import spacy


_nlp = spacy.load("en_core_web_lg")
LINKING_VERBS = {"seem", "become", "look", "feel", "sound", "taste", "appear", "remain", "stay"}
BE_VERBS = {"be", "am", "is", "are", "was", "were", "been", "being"}
def identify_be(doc: object, root:object, aux:list, index: int):
    found = False
    subject = None
    parts = []
    found = True if root.text.strip().lower() in BE_VERBS else False
    print(f"The currnet found state is {found}")
    print(f"Root index: {index} - Root: {root}")
    print(f"the current auxillaries are {aux}")

    for word in doc:
        if word.dep_ == "cc" and word.head.text == root.text:
            if root.children:
                for child in root.children:
                    subject = child if child.dep_ == "nsubj" else None
        if word.dep_ == "conj" and word.head == root.text:
            parts.append(" ".join(doc[subject.text.i:word.i - 1]), " ".join([subject.text, doc[word.text.i:]]))
    print(f"parts found:  {parts}")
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

    text = "I was a student and rented a room from a single mom with 2 young teenage kids in their apartment."
    text_doc = _nlp(text)
    root = None
    auxillaries = [token for token in doc if token.dep_ in ["aux", "auxpass"]]
    print(auxillaries)
    for w in text_doc:
        if w.dep_ == "ROOT":
            print(f"foun root:  {w.text}  index:  {root.i}")
            root = w
    identify_be(text_doc, root if root else '', auxillaries, root.i if root else 0)

