import re
import nltk
import spacy
from syntax import Syntax
import vocabulary as vocab
import depbug_messages as process

parts_of_speech = vocab.PARTS_OF_SPEECH
semantic_package=vocab.TERM_PACKAGE

_nlp = spacy.load("en_core_web_lg")


LINKING_VERBS = {"seem", "become", "look", "feel", "sound", "taste", "appear", "remain", "stay"}
BE_VERBS = {"be", "am", "is", "are", "was", "were", "been", "being"}
PASSIVE = []
text = "Incomes are classified by type and can be entered as recurring or non-recurring If you think you have income that was not entered, you can make a request to append your income Income forms are accessed in the 'Requests' button above. If you want to use the comm just enter 'add a new income source' or some alternative and I'll guide you through it Note that incomes can be automated and have their own settings in the system settings option"
text1 = "The Seattle Seahawks snatched the win from the New England Patriots and from Drake Maye's arm. Despite their second-half heroics not everyone came out smelling like a rose In fact, there was the distinct odor of a third-rate fish market hanging over some personnel and we know that ain't Pike Place."
text2 = "Each of the following members were from another country We thought they'd be willing to do an interview but they changed their minds."
text3 = "I have a book hand written....close to ending the last chapter (just thinking of how to close leaving the reader expecting the next adventure / experiences).....and, will be starting the manuscript for the spin off childrens book from the initial story line."
text15 = "I would really really like to try to get involved with this my only problem is everything seems to be in the Baltimore district and farther than that I currently am in well let me rephrase it places where I am able to live because of my work area Curtis Bay Maryland Brooklyn Maryland Brooklyn Park Maryland or Pasadena unlike the Rivera beachside if there are any rooms for up for rent in any of these areas can you please contact me and let me know thank you hope this reaches the link"
text5 = "I talked to my friend John He said he would be willing to help me with my project I asked him if he could come over tomorrow, and he said that would be fine I am looking forward to working with him."
text6 = "I talked to your friend Janice yesterday. She said she would be willing to help me with my project I asked her if she could come over tomorrow, and she said that would be fine. We are looking forward to working with each other."
text7 = "We went to Zion National park last summer and had a great time! The country scenery was breathtaking and we enjoyed hiking through the canyons, then Jesse saw a guided tour of the park and learned a lot about the history and geology of the area. Overall it was a wonderful experience and we can't wait to go back next year."
text8 = "I have a legitimate question; could it be that the starters didn't play enough in the preseason? I also heard a comment that this was the first season that the Broncos didn't have a team to practice against during training camp.I'm trying to be optimistic, if the team plays up to their potential, they can win against the Jaguars!"
text9 = "I don't miss those days lmao. When I was going to the methadone clinic and not doing it properly I'd have to spend a week sober peeing in jars to put in my freezer(my parents hated that but I told them I was selling it at  the clinic to ppl who needed it lmao) just so I had clean methadone pee cuz it had to have methadone in it and all my ppl also on methadone were using as well. It was so stressful when I'd stop caring and have no pee in time. It got to the point my grandma had to pee for me and I dropped my medicine in. Thank god I'm off all that even the methadone."
text10 = "I feel for you I was in the same situation almost 6 months ago. Keep praying and pushing forward you got this my love No where to go but up from here. Try finding some cleaning jobs. They pay high and you get that money directly in your pocket! That’s how I got stable , starting my cleaning company and I put my trust in god and his plan and now I am stable and don’t have to worry about where I’m going to sleep or if I’m going to have enough money. I’m praying for you and your family"
text11 = "I was a student and rented a room from a single mom with 2 young teenage kids in their apartment. One day I offered to make crepes for them. There was a misunderstanding and they thought it was going to be on a different day. So I was making the crepes and they were not home, until I was almost done making the whole batch and they came back, realized the misunderstanding, and said that they were coming back from a dinner at a friend's place but that was a great coincidence because they were just saying while walking home that they were still quite hungry. So they sat down with me, ate a few crepes and we had a great time."
text13 = "Vicks! Effing lifesaver. As a kid, I thought my Grammy was crazy! Got them with my first pregnancy, and boy was I desperate. Literally the ONLY THING that took the burn away!! You're welcome 🤗"
text14 = "I might need some help managing my budget, becasue it's not going so well for me."
text4= "We made the mistake of using a 'debt resolution' company. They charge a fee to do the work for you (I think we were charged 20% of settlement amount), but you can do the work yourself and save a lot of money. Most creditors would rather work with you than go through the effort of suing. They get a little angrier when you ignore them."

def classify_sentence(text_doc):
    doc = text_doc
    root_index = None
    be_form  = False

    for i, word in enumerate(text_doc, start = 1):
        print(f"Word {i}:  {word} -- Dependency :  {word.dep_} -- Word Head :  {word.head}")
    # 1. Find the root verb of the independent clause
    
    root = [token for token in doc if token.dep_ == "ROOT"][0]
    if not root:
        return None
    
    auxillaries = [token for token in doc if token.dep_ in ["aux", "auxpass"]]
    root_index = root.i
    aux_before_verb = [auxillaries[i] for i, a in enumerate(auxillaries) if a.i < root_index if root_index]
    print(aux_before_verb)
    be_form = identify_be(doc, root, auxillaries, root_index)
    # for w in doc:
    #     if w.head.text == root.text and w.dep_ in ["aux", "auxpass"] and w.text in BE_VERBS:
    #         print(f"found a be form {w}")

    print(f"The root verb is {root}")
    # be_form = True if root in BE_VERBS else False
    print(f"current be form is {be_form}")
    return be_form
    
    # if root:
    #     for i, word in enumerate(text_doc, start = 1):
    #         if word in BE_VERBS and word.dep_ in ["aux", "auxpass"]:
    #             print(f"found state {word} -- {word.dep_}")
    #             return "state_of_being"
    # aux_before_verb = [auxillaries[i] for i, a in enumerate(auxillaries) if a.i < root_index if root_index]
    # if aux_before_verb:
    #     for i, w in enumerate(doc, start = 0):
    #         if w.dep_ in ["aux", "auxpass"] and w.head.text == root
    
    # # If the root isn't a verb (e.g., in some parsed structures), find its verb head
    # if root.pos_ not in ("VERB", "AUX"):
    #     return "Other"

    # # 2. Extract the lemma (base form) of the main verb
    # # If there's a passive/auxiliary chain, evaluate the principal predicate verb
    # main_verb_lemma = root.lemma_.lower()

    # # Check for passive constructions (e.g., "are classified" -> main action is classify)
    # has_passive = any(child.dep_ == "passive" for child in root.children) or root.dep_ == "auxpass"

    # # 3. Classification logic
    # if main_verb_lemma in BE_VERBS and not has_passive:
    #     return "Be-form"
    # elif main_verb_lemma in LINKING_VERBS:
    #     return "Linking"
    # else:
    #     return "Other"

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

    # for i, word in enumerate(doc, start = 0):
    #     if word.dep_ == "nsubj" and word.head.dep == "ROOT":
    #         pass


    aux_before_verb = [aux[i] for i, a in enumerate(aux) if a.i < index if index]
    print(f"the current auxillaries before the verb are {aux_before_verb}")

    if aux_before_verb and root.text not in BE_VERBS :
        print(f"Both conditions are true for auxillary check")
 
        matches = [
        a for a in doc 
        if (dep := a.dep_) in ["aux", "auxpass"] and (head := a.head.text) == root.text
    ]
        print(f"auxillary word found connected to {matches}")
        found = True
    return found

        # for i, a in enumerate(aux_before_verb, start = 0):
        #     if a.dep_ in ["aux", "auxpass"] and a.head.text == root:
        #         found  = True
    # x = [a for a in aux_before_verb if (aux_before_verb and a.dep_ in ["aux", "auxpass"] and a.head.text == roo) else None]
    

    # for i, word in enumerate(doc, start = 1
    #     if word in BE_VERBS and word.dep_ in ["aux", "auxpass"]:
    #         print(f"found state {word} -- {word.dep_}")
    #         return "state_of_being"

text_scripts = re.compile(
    r"^(?P<prefix>.*?)"
    r"i'm|you're|we're|they're|it's|that's|",
    re.IGNORECASE
)

# test = text_scripts.match(text4)
# print(test)
# print(type(test))
# print(test.span)

SP_test = "That is a very pretty horse."
ST_test = "The water looks pretty close."
ab_test = "The party is at the church"
bc_test = "I can't wait til I get paid this week I think we get a bonus!"

# a = _nlp(text)
b = _nlp(text4)

final = []
test2 = []
clause_test = []
process.build_process_header(text="NLP sentence parser: Extraction")
analyzer = Syntax(text4, parts_of_speech=parts_of_speech, semantic_package=semantic_package)
process.start_phase(text="not needed", phase = analyzer._seperate_clauses)
# this = analyzer._seperate_clauses(text6)
for w in b[49:58]:
    print(w.i, w.text, w.dep_, w.ent_type_, w.ent_iob_)
test_deps = []
nc = []
patterns = []
# pos = nltk.pos_tag(text.split())
# # print(f"pos:  {pos}")# # boundaries = analyzer._find_boundaries(text)
# for phrase in this:
#     extracted = analyzer.get_complex_structure(phrase)
#     final.append(extracted)

# for i, phrase in enumerate(this, start = 1):
#     doc = analyzer._nlp(phrase)
#     # parts = analyzer.get_parts(phrase)
#     # deps = analyzer.get_dependencies(parts)
#     # extracted = analyzer.extract_semantic_clauses(phrase)
#     structures = classify_sentence(doc)
#     patterns.append(structures)
#     print(f"Sentence {i} -- {structures}")



    # test2.append(extracted)

    # test_deps.append(deps)
    # nouns = analyzer.get_noun_chunks(phrase)
    # nc.append(nouns)
# next_check = analyzer.get_noun_chunks(text)
# print(f"reestructured -- {final}")
# # # for word in a:
# # #     print(f"word:   {word}   dep:   {word.dep_}")

# # print()
# for word in b:
#     print(f"word:   {word}   dep:   {word.dep_}")


# frag = "Despite their second-half heroics, not everyone came out smelling like a rose."
# frag_doc = _nlp(frag)
# for t in frag_doc:
#     print(t.i, t.text, t.dep_, t.head.text, t.head.i)







# for i, part in enumerate(this, start = 1):
#     pattern = classify_sentence(part, deps)
# test_phrase = "I have a legitimate question; could it be that the starters didn't play enough in the preseason? I also heard a comment that this was the first season that the Broncos didn't have a team to practice against during training camp.I'm trying to be optimistic, if the team plays up to their potential, they can win against the Jaguars!"

# test_phrase =  "When the project was approved and the funding had been secured, the team, which was already understaffed, began working on features that were expected to reduce costs while customers were still reporting problems."
# test_phrase = "Apparently there was some confusion with the test and everyone failed."
# test_phrase = "Arguably one of the best QB's ever, Payton Manning retired in 2016."
# test_phrase = "I feel for you I was in the same situation almost 6 months ago. Keep praying and pushing forward you got this my love. No where to go but up from here. Try finding some cleaning jobs. They pay high and you get that money directly in your pocket! That’s how I got stable , starting my cleaning company and I put my trust in god and his plan and now I am stable and don’t have to worry about where I’m going to sleep or if I’m going to have enough money. I’m praying for you and your family"
# test_phrase = "I was certain that he would be at the party last night."
clauses = analyzer._seperate_clauses(text4)
# d = analyzer._nlp(text11)
final = [text4]
# print(d)
# p = classify_sentence(d)
# print(clauses)
# for phrase in clauses:
#     extracted = analyzer.get_complex_structure(phrase)
#     final.append(extracted)
print(final)



# # d = analyzer._nlp(test_phrase)
for part in final:
    d = analyzer._nlp(text4)
    print(part)
    p = classify_sentence(d)
    print(f"analized:  {part} -- be structure:  {p}")
doc = analyzer._nlp(text4)
for i, word in enumerate(doc, start = 1):
    if word.children:
        for w in word.children:
            print(f"Children : {w.text} -- child dep :  {w.dep_} child head {w.head}  child lemma:  {w.lemma_}")

    print(f"Word {i}:  {word} -- Dependency :  {word.dep_} -- Word Head :  {word.head}  lema: {word.lemma_}")
    print(p)
print(clauses)


# def get_complex_structure(sentence):
#             """
#             Extracts embedded question/request from complex sentences.
#             E.g., "If I leave, who will be in charge" → "who will be in charge"
#             """
#             print()
#             print(f"")
#             print(f"getting complext structure parts for:\n{sentence}")


#             # parts = []
#             my_tokes = analyzer.get_parts(sentence)
#             incdices = []
#             no_comma_indices = []

#             print(f"parts to analyze:  {my_tokes}")

#             pattern = r'^\s*\S.*\S?\s*,\s*\S.*\S?\s*$'
#             comma_check = bool(re.match(pattern, sentence))

#             clause_role = "independent"
#             if comma_check:
#                 print(f"found pattern match for a comma based prep.")
#                 print(my_tokes[0].lower())

#                 if my_tokes[0].lower() in self.conjunctions \
#                                         or my_tokes[0].lower() in self.prepositions \
#                                         or my_tokes[0].lower() in self.auxilaries \
#                                         or my_tokes[0].lower() in self.subordinates \
#                                         or my_tokes[0].lower().endswith("ing") \
#                                         or my_tokes[0].lower().endswith("ly"):
#                     print()
#                     print(f"found conjunction or prepostional word -- {my_tokes[0]}")

#                     # Check for comma-separated structure
#                     print(f"the word {my_tokes[0]} was found in one of the lists.")
#                     print(f" the tokens match the pattern {pattern}")
#                     if my_tokes[0].lower() == 'if':
#                         clause_role = "dependent"
#                     return self._structured_parts(sentence, clause = clause_role)                        
#                 else:
#                     doc = self._nlp(sentence)
#                     for idx, term in enumerate(my_tokes):
#                         t = term.lower()

#                         if t in self.prepositions or t in self.conjunctions or t in self.auxilaries:
#                             # look ahead safely
#                             if idx + 1 < len(my_tokes):
#                                 nxt = my_tokes[idx + 1].lower()

#                                 if nxt in ["i", "we", "you", "they", "those", "these", "that", "this"] \
#                                 or nxt in self.WH_STARTERS \
#                                 or nxt == "of"\
#                                 or doc[1].dep_ == "neg":

#                                     left, right = sentence.split(",", 1)

#                                     left = left.rstrip()          # remove trailing space
#                                     right = ", " + right.lstrip() # attach comma cleanly to right clause

#                                     restructured = ''.join([left, right])
#                                     return self._structured_parts(restructured)
#                                     # return parts[0] if self.strict_pos else parts


#             else:
#                 # No comma - search for wh-word or modal within sentence
#                 print("checking complex pattterns")
#                 matches = r'|'.join(re.escape(word) for word in self.conjunctions + self.prepositions + self.auxilaries + self.pronouns + self.subordinates)
#                 pattern = rf"\b({matches})\b"

#                 print(f"cmoplext structure no commma matches -- {matches}")

#                 print(pattern)
#                 findings = list(re.finditer(pattern, sentence))

#                 if findings:
#                     a = None
#                     b = None
#                     for match in findings:
#                         a = match.group()
#                         b = match.start()
#                         print(a, b)
#                     # Find first wh-word or modal and return from there
#                     print(f"found a match for the pattern {pattern} at index {b if b else ''} ")
#                     print("prepositinoal match")
#                     print(match)
#                     wh_index = None
#                     modal_index = None
#                     print(f"wh index: {wh_index}, modal index: {modal_index}")
#                     for i, tok in enumerate(my_tokes):
#                         if tok.lower() in self.WH_STARTERS and wh_index is None:
#                             print(f"found a wh-word at index {i}")
#                             print(f"the word {tok} was found in the list of wh starters")
#                             wh_index = i
#                         elif tok.lower() in self.REQ_STARTERS and modal_index is None:
#                             print(f"found a modal at index {i}")
#                             print(f"the word {tok} was found in the list of request starters")
#                             modal_index = i
#                     print()
#                     # Prefer wh-word over modal
#                     if modal_index is not None and my_tokes[modal_index] in self.auxilaries:
#                         print("the current projection of a modal index and conjunctions is true")
#                         return " ".join(my_tokes)
#                     if modal_index is not None and my_tokes[modal_index - 1].lower() in ['i', 'we', 'they', 'he', 'she', "i'm", "i've", "we've", "he's", "she's", "they've"]:
#                         start = max(0, modal_index - 1)
#                         return " ".join(my_tokes[start:]) if self.strict_pos else [" ".join(my_tokes[0:start]), " ".join(my_tokes[start:])]
#                     if wh_index is not None and my_tokes[wh_index -1] not in self.conjunctions:
#                         return " ".join(my_tokes[wh_index:]) if self.strict_pos else [" ".join(my_tokes[0:wh_index]), " ".join(my_tokes[wh_index:])]
#                     elif modal_index is not None:
#                         return " ".join(my_tokes[modal_index:]) if self.strict_pos else [" ".join(my_tokes[:modal_index]), " ".join(my_tokes[modal_index:])]
#                     elif modal_index is None and wh_index is None:
#                         print("both indexes are none")
#                         doc = self._nlp(sentence)
#                         for i, word in enumerate(doc):
#                             if i < len(doc) - 2:  # Ensure we don't go out of bounds
#                                 if str(word.dep_) in ["pobj", "advicl", "mark"] and (str(doc[i +1].dep_) in ["nsubj", "nsubjpass"] and str(doc[i + 2].dep_) in ["ROOT"]):
#                                     print(f"found word as a pobj:  {word.text}")
#                                     check = word.i #max(0, i)
#                                     print(f"word found at index {check}")
#                                     print(my_tokes[check])
#                                     return " ".join(my_tokes[check:]) if self.strict_pos else [" ".join(my_tokes[:check]), " ".join(my_tokes[check:])]
#                                 elif str(word.dep_) in ["pobj", "advcl", "mark"] and str(doc[i +1].dep_) in ["nsubj", "nsubjpass"]:
#                                     print(f"found word as a pobj:  {word.text}")
#                                     check = word.i #max(0, i)
#                                     print(f"word found at index {check}")
#                                     print(my_tokes[check])
#                                     return " ".join(my_tokes[check:]) if self.strict_pos else [" ".join(my_tokes[:check +1]), " ".join(my_tokes[check +1:])]
                        
#             return  " ".join(my_tokes)
# def get_clause_boundaries(root):
#     """Given the matrix ROOT, return (main_clause_tokens, detached_clauses)
#     where detached_clauses are the advcl/relcl children peeled off."""
#     detached = []
#     main_tokens = []

#     for token in root.subtree:
#         # find the "attachment point" — walk up to see if any ancestor
#         # (other than root itself) is an advcl or relcl
#         blocked = False
#         cur = token
#         while cur != root:
#             if cur.dep_ in ("advcl", "relcl"):
#                 blocked = True
#                 break
#             cur = cur.head
#         if blocked:
#             continue
#         main_tokens.append(token)

#     # separately, collect the detached clause roots themselves
#     for child in root.children:
#         if child.dep_ in ("advcl", "relcl"):
#             detached.append(list(child.subtree))

#     return main_tokens, detached
# bc_test = "When I saw the car I thouguht it was green."
# doc = analyzer._nlp(bc_test)

# tokens, parts = get_clause_boundaries()