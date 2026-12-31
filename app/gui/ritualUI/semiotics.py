# import re
# import nltk
# import spacy
# import time
# import vocabulary as vocab

# parts_of_speech = vocab.PARTS_OF_SPEECH
# subordinates = parts_of_speech["subordinates"]
# _nlp = spacy.load("en_core_web_lg")
# qualifiers = {"each", "every", "all", "many", "most", "much", "few", "little", "plenty", "mulitiple"\
#               "countless", "any", "enough", "both", "either", "neither", "various", "considerable"\
#                 "ample", "half", "minimum", "minimal", "so", "maximum"}

# Frequency = ["never", "rarely", "seldom", "infrequently", "eventually", "briefly", "sometimes", "often", "frequently", "regularly",  "always"]
# Certainty =  ["unlikely", "basically", "might", "could", "possibly", "probably", "genrally", "essentially", "definitely" , "inevitaibley"]
# Magnitude =  ["slightly", "somewhat", "quite", "considerably", "mostly","very", "so", "extremely", "too"]


# BE_VERBS = {"be", "am", "is", "are", "was", "were", "been", "being", "have"}
# AUXILLARIES = ["can", "could", "will", "would", "may", "might", "shall", "should", "must", "do", "don't"]
# # CONTEXT = {
# # "hardship": [
# #     "broke", "struggling", "stressed", "worried", "anxious",
# #     "behind", "late", "can't pay", "can't afford", "overwhelmed",
# #     "tight", "short", "short on money, 'can't open', cannot open', won't work', 'will not work',"
# #     "'will not open', 'doesn't open', doensn't load', didn't load', can't do', cannot do', won't do anything',"
# #     "'crashes, '"
# # ]},


# PARTS_OF_SPEECH = {
#     "conjunctions": ["and", "but", "or", "so", "for", "after", "nor", "yet"],
#     "prepositions": ["for", "after", "before", "during", "with", "without", "in"],
#     "auxillaries": ["can", "could", "will", "would", "may", "might", "shall", "should", "must", "do", "don't"],
#     "pronouns": ["i", 'it', "we", 'they', 'them', 'us', 'me', 'my', 'our', 'he', 'his', 'her', 'she', 'mine', 'our', 'their', "those"],
#      "formaiities": ["undoubtedly", "surely", "indeed", "invariably", "unfortunately", "certainly", "arguably", "fortunately", "reportedly", "ultimately", "however"],
#       "subordinates": ["if", "when", "that", "because", "although", "despite", "however", \
#                        "when", "since", "before", "after", "during", "everytime", "whenever", \
#                         "anytime", "just", "until", "while", "unless"] }




# CLITICS = ("'", "’")


    

# def smart_join(tokens):
#     out = ""
#     for tok in tokens:
#         text = tok.text if hasattr(tok, "text") else tok
#         is_clitic = text.startswith(("'", "’")) or text.lower() == "n't"
#         if out and not is_clitic:
#             out += " "
#         out += text
#     return out


# new_signal = None
# comp_signal = None
# semiotic_dimensions = []
# # all_findings = []
# # final_conj = []
# # final_ccomp = []
# # final_root = []
# # final_rel = []
# # complete = []
# # def yield_dependency_associations(my_doc):

# def yield_dependency_associations(my_doc, all_findings:list, complete:list):


#     final_root = []
#     final_ccomp = []
#     final_conj = []
#     final_rel = []
#     final_adv = []
#     text_doc = my_doc
#     print("==============================================================================")
#     print(f"Enterine Yodea -- yield oribital dependency and emotinal associations")
#     print("==============================================================================\n\n")

#     # print(f"Word {word.i}:  {word} -- Dependency :  {word.dep_} -- Word Head :  {word.head}  lema: {word.lemma_}\n\n")

#     def find_relation(doc, word):
#         """Finds prepolstionas and related context. returns a preposltional strin"""
#         article = None
#         prep_subject = None
#         describers = None
#         dobj = None
#         aux = None
#         x = None
#         r = None
#         rm = None
#         d = None
#         m = None

#         print("find relations is being called")
#         prep_object = [w for w in word.children if w.dep_ in ["pobj", "pcomp"]]
#         print(f"the prep object is {prep_object[0] if prep_object else 'no prepositonal object found'}")
#         relational_modifiers = [w for w in prep_object if w.children and w.dep_ in ["compound", "advmod", "amod"]]
#         article = " ".join(x for x in [d.text for d in word.children if word.children and d.dep_ == "det"] if x)
        
#         if prep_object and prep_object[0].children:
#             prep_subject = " ".join([w.text for w in prep_object[0].children if w.dep_ in ["compound", "poss", "nsubj"]])
#             describers = " ".join([w.text for w in prep_object[0].children if w.dep_ in [ "compound", "amod", "advmod"]])
#             dobj = " ".join([w.text for w in prep_object[0].children if prep_object[0].children and w.dep_ == "dobj" ])
#             aux = " ".join(x for x in [w.text for w in prep_object[0].children if w.dep_ in ["aux", "auxpass", "neg"]])

#         if relational_modifiers:
#             x, r, rm, d, m = expand_argument(text_doc, relational_modifiers[0])


#         final_aux = smart_join([prep_subject if prep_subject else '', aux if aux else ""])
#         relation = " ".join(x for x in [word.text, final_aux if final_aux else '', prep_object[0].text if prep_object else '', article if article else '',   dobj if dobj else '', relational_modifiers if relational_modifiers else ''] if x)
#         return relation, relational_modifiers, describers



#     def expand_argument(doc:object, word:str) -> str:
#         """Expands arguments with xcomp dependencies and prepositions"""
#         extender = None
#         relation = None
#         modifiers = None
#         descriptions = None
#         relation_moodifiers = None
#         x = None
#         r = None
#         rm = None
#         d = None
#         m = None
#         print()
#         print(f"expanding argument for the word {word.text}")
#         prep = [w for w in word.children if word.children and w.dep_ == "prep"]
#         aux = [w for w in word.children if word.children and w.dep_ in ["aux", "auxpass", "neg"]]
#         clause = None
#         subj_expression = " ".join(x for x in [w for w in word.children if w.dep_ in ["compound", "appos", "nsubj", "nsubjpass", "expl"]] if x)
#         possessives = " ".join([w.text for w  in word.children if word.children and w.dep_ == "poss"])
#         det = " ".join([w.text for w in word.children if (word.children and w.dep_ == "det")])
#         complements = [w.text for w in word.children if word.children and w.dep_ in ["acomp", "advcomp"]]
#         modifiers = " ".join(x for x in [w.text for w in word.children if word.children and w.dep_ in ["amod", "advmod"]])
#         print()
#         print(f"elements\n----------\n"
#               f"subject: {subj_expression if subj_expression else "none"}\n"
#               f"determiner: {det if det else "none"}\n"
#               f"compliments: {comlements if complements else "none"}\n"
#               f"modifiers: {modifiers if modifiers else "none"}")
#         if aux:
#             for sign in aux[0].children:
#                 if sign.dep_ in ["aux", "auxpass"]:
#                     extender = sign
#             if prep:
#                 relation, relation_moodifiers, descriptions = find_relation(doc, word)

#         if complements:
#             x, r, rm, d, m = expand_argument(text_doc, complements[0])

#         final_comp = " ".join(x for x in  [w.text for w in complements] if x)
#         expanded = " ".join(z for z in [possessives, subj_expression, extender.text if extender else '', " ".join(z for z in [w.text for w in aux] if z), det if det else '', word.text, final_comp if final_comp else '', x if x else '']if z) 
#         return expanded, relation, relation_moodifiers, modifiers, descriptions


#     def clarify(doc, word):
#         dirobj = None
#         compliment_expression = None
#         descriptions = None
#         comp_subject = [w for w in word.children if w.dep_ == "nsubj"]
#         dirobj = [w for w in word.children if word.children and  w.dep_ in ["pobj", "dobj"]]

#         try:
#             if comp_subject:
#                 comp_subject = comp_subject[0]
#                 compliment_expression = " ".join([w.text for w in comp_subject.children if w.dep_ in ["amod", "compound"]])
#         except IndexError:
#             print(f"The list for comp subject in {__name__} is out of range")
#             comp_subject = None
#             compliment_expression = None
#         try:
#             if dirobj:
#                 dirobj = dirobj[0]
#                 descriptions = " ".join([w.text for w in dirobj.children if w.dep_ in ["amod", "compound"]])
#         except IndexError:
#             print(f"The list for comp subject in {__name__} is out of range")
#             descriptions = None
#         return comp_subject, dirobj, compliment_expression, descriptions
    

#     def qualify(qualifier, frequencies):
#         if not qualifier:
#             if frequencies:
#                 for child in freq_modifier[0].children:
#                     for grandchild in child.children:
#                         if grandchild.dep_ in ["advmod", "amod"]:
#                             qualifier = [grandchild]
#         return qualifier


#     # def get_context(word):
#     #     context_modifiers = [w for w in word.children if word.children and w.dep_ in ["pobj"]]
#     #     context = " ".join([w.text for w in context_modifiers if w.children and w.dep_ in ["advmod", "amod", "compound"]])
#     #     return context

#     for word in my_doc:
#         observations = {}
        
#         time.sleep(0.5)
#         if word.dep_ in ["ROOT"] and word.text.lower():
#             articles = None
#             subject = None
#             subject_token = None
#             expression = None
#             det = None
#             dirobj = None
#             clause_obj = None
#             comp_subject = None
            
#             possessive = None
#             explative = None
#             subject_modifiers = None
#             verb_modifiers = None
#             complement_modifiers = None
#             object_modifiers = None
#             comp_subject_modifiers = None
#             verb_modifiers = None
#             relational_modifiers = None
#             subject_bond = None
#             quantifier = None
#             qualifier = None
#             freq_modifier = None
#             relational = None
#             extended_relation = None
#             details = None # stand in for complement modifiers
#             clause_details = None
#             clause_description = None
#             descriptions = None # was object_modifiers
#             clarifications = None # was comoplement modifiers
#             modifiers = None
#             context = None
#             bond = None
#             root_bond = None
            
            
#             print(f"Analyzing root proposition for word - {word.text} -- dependency: {word.dep_} -- head: {word.head} -- head dep: {word.head.dep_} -- lemma: {word.lemma_}")
#             print("------------------------------------------------------------------------------------------------------------------------------------------\n\n")

#             subject_token = [w for w in word.children if w.dep_ in ["compound", "nsubj", "nsubjpass", "expl"]]
#             subject = [w.text for w in word.children if w.dep_ in ["compound", "nsubj", "nsubjpass", "expl"]]
#             auxillary_tokens = [x for x in word.children if x.dep_ in ["aux", "auxpass", "neg"]]
#             root_token = [w for w in my_doc if w.dep_ == "ROOT"]
#             auxillaries = [w.text for w in auxillary_tokens] 
#             root = [x.text for x in root_token]
            

#             print(f"<< Root: {root}\nAuxillaries: {auxillaries}\nSubject: {subject} >>")
            
#             if not root:
#                 time.sleep(0.5)
#                 print(f"no root or subject found for word {word.text} -- skipping to next word")
#                 return          

#             if word.children:
#                 time.sleep(0.5)
#                 for child in word.children:
   
#                     print(f"Word : {word.text} -- child : {child.i}:  {child} -- Dependency :  {child.dep_} -- Word Head :  {child.head}  lema: {word.lemma_}\n\n")

#                     # if (child.dep_ == "prep") and child.children:
#                     #     time.sleep(0.5)
#                     #     print(f"the word {child.text} is a preposition and has children")
#                     #     det = None
#                     #     dirobj = [w for w in word.children if w.dep_ in ["dobj", "attr"]]
                        
#                     #     relational, relational_modifiers, descriptions = find_relation(text_doc, child)
                        
#                     #     if dirobj and dirobj[0].children:
#                     #         det = " ".join(x for x in [w.text for w in dirobj[0].children if w.dep_ == "det"] if x)
#                     #         object_modifiers = " ".join(x for x in [w.text for w in dirobj[0].children if w.dep_ in ["amod", "compound"] and not w.pos_ in ["PROPN"]] if x)
#                     #         possessive = " ".join(x for x in [w.text for w in dirobj[0].children if w.dep_ in ["poss"]] if x)
                        
#                     #     print(f"the possiseve should be set to 'my' -- {possessive}")
#                     #     expression = " ".join(x for x in [det, possessive, dirobj[0].text if dirobj else ''] if x)

                    
    
#                     #     s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
#                     #     bond = " ".join(x for x in [s.text for s in s_link] if x)

#                     if child.dep_ == "mark" and child.children:
#                         time.sleep(0.5)
#                         print(f"the word {child.text} is a preposition and has children")
#                         det = None
#                         dirobj = [w for w in word.children if w.dep_ in ["dobj", "attr"]]
#                         relational, relational_modifiers, descriptions = find_relation(text_doc, child)
                        
#                         if dirobj and dirobj[0].children:
#                             det = " ".join([w.text for w in dirobj[0].children if w.dep_ == "det"])
#                             object_modifiers = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["amod", "compound"] and not w.pos_ in ["PROPN"]])
#                             possessive = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["poss"]])
#                         print(f"the possiseve should be set to 'my' -- {possessive}")
#                         context = get_context(child)
#                         expression = " ".join(x for x in [det if det else '', possessive if possessive else '', dirobj[0].text if dirobj else ''] if x)

                    
    
#                         s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)
                    
#                     elif child.dep_ ==  "ccomp" or child.dep_ == "relcl":
#                         time.sleep(0.5)
#                         x_prep = None
#                         print(f"the word {child.text} is a ccomp and has children")
#                         prep = [w for w in child.children if child.children and w.dep_ == "prep"]
#                         aux = smart_join([w for w in child.children if w.dep_ in ["aux", "auxpass", "neg"]])
#                         det = [w for w in child.children if w.dep_ == "det"]
#                         attributive = [w for w in child.children if w.dep_ == "attr"]
#                         comps = [w for w in child.children if w.dep_ in ["acomp", "advcomp"]]
#                         details = " ".join([w.text for w in child.children if w.dep_ in ["compound","amod", "advmod" ]])

#                         s_link = [w for w in child.children if child.children and w.dep_ == "cc"]
#                         if s_link:
#                             bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                         extended = " ".join(x for x in [w.text for w in child.children if child.children and w.dep_ in ["conj"]] if x)

#                         x = [w for w in child.children if child.children and w.dep_ == "conj"]
#                         if x:
#                             x_prep = [w for w in x[0].children if x and x[0].children and w.dep_ == "prep"]
#                         if x_prep:
#                             relational, relational_modifiers, descriptions = find_relation(text_doc, x_prep[0])
#                         comp_subject, clause_obj, clarifications, descriptions = clarify(text_doc, child)
                        
#                         if child.dep_ == "ccomp":
#                             expression = " ".join(x for x in [comp_subject.text if comp_subject else '', aux, child.text, comps[0].text if comps else '', clause_obj.text if clause_obj else '', bond, extended] if x)
#                         if child.dep_ == "relcl":
#                             expression = " ".join(x for x in [comp_subject.text, child.text, clause_obj.text] if x)
#                         if prep:
#                             relational, relational_modifiers, descriptions = find_relation(text_doc, child)

#                         print(f"Clause objects: {clause_obj.text if clause_obj else 'None'}\nDeterminers:  {det[0].text if det else 'None'}\nAuxillaries:  {aux if aux else 'None'}\nCompliment:  {expression if expression else 'None'}")


#                     elif child.dep_ == "acomp":
#                         time.sleep(0.5)
#                         print(f" the word {child.text} is a acomp")
#                         x_prep = None
#                         s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
#                         if s_link:
#                             bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                         extended = " ".join(x for x in [w.text for w in child.children if child.children and w.dep_ in ["conj"]] if x)
#                         # details = " ".join(x for x in [w.text for w in child.children if child.children and w.dep_ in ["acomp", "advcomp"]] if x)

#                         prep = [w for w in child.children if child.children and w.dep == "prep"]
#                         x = [w for w in child.children if child.children and w.dep_ == "conj"]
#                         if x:
#                             x_prep = [w for w in x[0].children if x and x[0].children and w.dep_ == "prep"]
#                         if x_prep:
#                             relational, relational_modifiers, descriptions = find_relation(text_doc, x_prep[0])
#                         # elif prep:
#                         #     relational, relational_modifiers, descriptions = find_relation(text_doc, child)                            
#                         # sub, obj, clarifications, descriptions = clarify(text_doc, child)
#                         comp_subject, clause_obj, clarifications, details, descriptions  = expand_argument(text_doc, child)
#                         if not relational:
#                             prep = [w for w in word.children if word.children and w.dep_ == "prep"]
#                             if prep:
#                                 relational, relational_modifiers, descriptions = find_relation(text_doc, x_prep[0])
#                         expression = " ".join(x for x in [comp_subject if comp_subject else '', bond if extended else '', clause_obj if clause_obj else '', extended] if x)

#                         # expression = " ".join(x for x in [child.text, bond, details, context, extended] if x)
#                         print(f"Clause objects: {child.text if child else 'None'}\nCompliment:  {expression if expression else 'None'}")


                    
#                     elif child.dep == "npadvmod":
#                         # conditional = " ".join(x for x in[w.text for w in child.children if child.children and w.dep_ in ["amod", "advmod"]] if x)
#                         # det = " ".join(x for x in [w.text for w in child.children if child.children and w.dep_ == "det"] if x)
#                         # nsubj = " ".join(x for x in[w.text for w in child.children if child.children and w.dep in ["poss", "nsubj", "nsubjpass"]] if x)
#                         # details = " ".join(x for x in [w.text for w in child.children if child.children and w.dep_ in ["acomp", "advcomp"]] if x)                        

#                         s_link = [w for w in child.children if child.children and w.dep_ == "cc"]
#                         if s_link: 
#                             bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                         extended = " ".join(x for x in [w.text for w in child.children if child.children and w.dep_ in ["conj"]] if x)

#                         comp_subject, clause_obj, clarifications, details, descriptions  = expand_argument(text_doc, child)

#                         expression = " ".join(x for x in [comp_subject if comp_subject else '', bond if extended else '', clause_obj if clause_obj else '', extended] if x)

#                     elif child.dep_ == "dobj":
#                         abond = None
#                         prep = [w for w in child.children if child.children and w.dep_ == "prep"]
#                         s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
#                         # aux = smart_join([w for w in child.children if w.dep_ in ["aux", "auxpass", "neg"]])
#                         # det = " ".join(x for x in [w.text for w in child.children if w.dep_ == "det"] if x)
#                         # sub = " ".join(x for x in [w.text for w in child.children if child.children and w.dep_ in ["nsubj", "nsubjpass"]] if x)
#                         # details = " ".join(x for x in [w.text for w in child.children if child.children and w.dep_ in ["amod", "advmod"]] if x)
#                         comp_subject, clause_obj, clarifications, details, descriptions  = expand_argument(text_doc, child)

#                         if s_link:
#                             bond = " ".join(x for x in [s.text for s in s_link] if x)
                        
#                         if prep:
#                             relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])

#                         expression = " ".join(x for x in [comp_subject if comp_subject else '', clause_obj if clause_obj else '']if x)
                        

#                     elif child.dep_ in ["attr", "xcomp"]:
#                         time.sleep(0.5)
#                         expansion = None
#                         # det = " ".join(x for x in[w.text for w in child.children if child.children and w.dep_ == "det"] if x)
#                         # details = " ".join(x for x in [w.text for w in child.children if child.children and w.dep_ in ["amod", "advmod"]] if x)
#                         free_modifier = [w for w in child.children if child.children and w.dep_ in ["xcomp", "acl"]]
                        
#                         comp_subject, clause_obj, clarifications, details, descriptions  = expand_argument(text_doc, child)
#                         print(f"expansion:\ncomp subject: {comp_subject if comp_subject else "none"}\n"
#                               f"clause object: {clause_obj if clause_obj else "none"}\n"
#                               f"clarification: {clarifications if clarifications else "none"}\n"
#                               f"descriptions: {descriptions if descriptions else "none"}")
                        
#                         if free_modifier:
#                             print(f"found free modifier : {free_modifier[0].text}")
#                             expansion, extended_relation, context, clause_details, clause_descriptions = expand_argument(text_doc, free_modifier[0])
#                             print(f"found second expansion:\ncomp subject: {comp_subject if comp_subject else "none"}\n"
#                                 f"clause object: {clause_obj if clause_obj else "none"}\n"
#                                 f"clarification: {clarifications if clarifications else "none"}\n"
#                                 f"descriptions: {descriptions if descriptions else "none"}")
#                         expression = " ".join(x for x in[ comp_subject if comp_subject else '', clause_obj if clause_obj else '', expansion if expansion else ''] if x)
                        
#                         s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
#                         if s_link:
#                             bond =  " ".join(x for x in [s.text for s in s_link] if x)

#             print(f"subject_ling -- {subject_bond}")
#             if word.children:
#                 print("yes ther's  children")
#                 s_link = [w for w in word.children if word.children and w.dep_ == "cc"]
#                 root_bond =  " ".join(x for x in [s.text for s in s_link] if x)
#             print(f"subject link after {root_bond}")
#             if subject:
#                 print("there is a subject")

#             if subject and not subject_token:
#                 subject_toks = []
#                 for tok in text_doc:
#                     if tok.text in subject:
#                         subject_token = [tok]
   
#             if not subject:
#                 print(f"still no subject found")
#                 continue
            
#             if not subject_token:
#                 articles = ''
#                 subject_modifiers = ''
#             else:
#                 articles = " ".join(x.text for x in [w for w in subject_token[0].children if subject_token and w.dep_ in ["det"]] if x)
#                 subject_modifiers = " ".join(x for x in [w.text for w in subject_token[0].children if (subject_token[0].children and w.dep_ in ["advmod", "amod", "compound"])])
#             verb_modifiers = " ".join(x for x in[w.text for w in word.children if (word.children and w.dep_ in [ "compound", "appos", "advmod", "amod"] and w.pos_ not in ["PROPN"])] if x)


#             time.sleep(0.5)
#             joined_root = None
#             root_expression = None
#             root_conjunction = None
#             print(f"checking root join process")
#             print(f"root:  {word.text}")
#             print(f"subject:  {subject[0]}")
#             print(f"THE EXPRESSION BEFOE THE ROOT_EXPRESSION:  {expression}")
#             if word.text in ["'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
#                 toks = f"{" ".join(subject) if subject else ''}" + " " + f"{word.text}"
#                 toks = toks.split()
#                 joined_root = smart_join(toks + auxillaries)
#                 root_conjunction = word.text
#             print(f"joined root: {joined_root if joined_root else "no joined root"}\nsubject: {subject}\nauxillary tokens: {auxillaries}")
#             parts = smart_join([joined_root] if joined_root else subject + auxillaries)
#             if word.text not in ["am", "is", "are", "was", "were", "be", "been", "being", "'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
#                 root_expression = word.text
#                 expression = " ".join(x for x in [root_expression if joined_root else '', expression] if x)
#             signal = " ".join(x for x in [possessive, articles, parts if (subject and parts) else '', explative, word.text if (not joined_root and not root_expression ) else root_expression if not joined_root else ''] if x)
            
#             print(f"Final signal for root proposition:  {signal if signal else 'None'}")
#             if signal and subject:
#                 print(f"setting dict with link:  {subject_bond}")
#                 observation = observations[f"ccomp_{word.i}"] = {
#                     "system" : "root",
#                     "signifier": signal if signal else None,
#                     "expression" : expression if expression else None,
#                     "subject_charge" : subject_modifiers if subject_modifiers else None,
#                     "object_charge" : object_modifiers if object_modifiers else None,
#                     "verb_charge" : verb_modifiers if verb_modifiers else None,
#                     "compliment_charge" : complement_modifiers if complement_modifiers else None,
#                     "comp_subject_charge" : comp_subject_modifiers if comp_subject_modifiers else None,
#                     "relational_signal" : relational_modifiers if relational_modifiers else None,
#                     "subject_bond" : subject_bond if subject_bond else None,
#                     "relation" : relational if relational else None,
#                     "extended" : extended_relation if extended_relation else None,
#                     "relational_link" : extended_relation if extended_relation else None,
#                     "bond" : bond if bond else None,
#                     "clarifications" : clarifications if clarifications else None,
#                     "descriptions" : descriptions if descriptions else None,
#                     "detaild_descriptons" : clause_description if clause_description else None,
#                     "details" : details if details else None,
#                     "clause_details" : clause_details if clause_details else None,
#                     "context" : context if context else None,
#                     "modifiers" : modifiers if modifiers else None, 
#                     "root_bond" : root_bond if root_bond else None
                 
#                 }
       
#                 final_root.append(observation)




#         time.sleep(0.5)
#         if word.dep_ == "ccomp" and word.text.lower() and word.text not in AUXILLARIES:

#             print()
#             print(f"Analyzing clause comp proposition for word - {word.text} -- dependency: {word.dep_} -- head: {word.head} -- head dep: {word.head.dep_} -- lemma: {word.lemma_}")
#             print("------------------------------------------------------------------------------------------------------------------------------------------\n\n")            

#             articles = None
#             subject = None
#             subject_token = None
#             expression = None
#             det = None
#             dirobj = None
#             comp_subject = None
#             possessive = None
#             explative = None
#             subject_modifiers = None
#             verb_modifiers = None
#             complement_modifiers = None
#             object_modifiers = None
#             comp_subject_modifiers = None
#             verb_modifiers = None
#             relational_modifiers = None
#             subject_bond = None
#             quantifier = None
#             qualifier = None
#             freq_modifier = None
#             relational = None
#             extended_relation = None
#             details = None # stand in for complement modifiers
#             descriptions = None # was object_modifiers
#             clarifications = None # was comoplement modifiers
#             context = None
#             bond = None
#             comp = None
#             root_bond = None
#             qualifier = None


#             auxillaries = [w.text for w in word.children if w.dep_ in ["aux", "auxpass", "neg"]]
#             attributive  = " ".join(x for x in [w.text for w in word.children if (word.children and w.dep_ == "attr")] if x)
#             verb_modifiers = [w for w in word.children if w.dep_ in ["advmod", "amod"]]
#             dobj = [w for w in word.children if (word.children and w.dep_ == "dobj")]
#             subj_articles = " ".join(x for x in [w.text for w in word.children if (word.children and w.dep_ == "det")] if x)
#             subject = [w for w in word.children if word.children and w.dep_ in ["nsubj", "nsubjpass", "compound", "expl"]]
            
#             if word.head.dep_ == "ROOT":
#                 time.sleep(0.5)
#                 det = None
#                 modifier = None
#                 attributive = None
#                 dobj = None
#                 subject = None
    
       
#                 s_link = [w for w in word.head.children if word.head.children and w.dep_ == "cc"] 
#                 subject_bond =  " ".join(x for x in [s.text for s in s_link] if x)
                
#                 for child in word.head.children:
#                     if child.dep_ in ["nsubj", "nsubjpass", "compound"]:
#                         subject = [child]
#                         s_link = [w for w in child.children if child.children and w.dep_ == "cc"]
#                         subject_bond =  " ".join(x for x in [s.text for s in s_link])
                


#                 # if dobj:
#                 #     det = " ".join(x for x in [w.text for w in dobj[0].children if (dobj[0].children and w.dep_ == "det")] if x)
#                 # if dobj and dobj[0].children:
#                 #     print(f"dobj found in the wrod {dobj[0].text}")    
#                 #     descriptions = [w.text for w in dobj[0].children if (dobj[0].children and w.dep_ in ["compound", "advmod", "amod"] and w.pos_ not in "PROPN")]
#                 #     expression = " ".join(x for x in [det, modifier, dobj[0].text if dobj else '', attributive] if x)
#                 #     print(f" complliment found for dobj:  {expression}")

                
                
#                 freq_modifier = None
#                 if verb_modifiers:
#                     freq_modifier = [w for w in verb_modifiers[0].children if (verb_modifiers and verb_modifiers[0].children and w.dep_ in ["npadvmod"])]
#                     qualifier = [w for w in freq_modifier if (freq_modifier and freq_modifier[0].children and w.dep_ in ["npadvmod", "nummod"])]
#                 if not freq_modifier:
#                     qualifier = qualify(qualifier, freq_modifier)
#                 if verb_modifiers and freq_modifier:
#                     verb_modifiers = " ".join(x for x in [freq_modifier[0].text if freq_modifier else '', verb_modifiers[0].text if verb_modifiers else ''] if x)
#                 else:
#                     verb_modifiers = verb_modifiers[0].text if verb_modifiers else ''

#                 print(f"first compliment found : {expression if expression else 'None'}")
#                 print(f"Clause objects: {dobj[0].text if dobj else 'None'}\nDeterminers:  {det if det else 'None'}\nAuxillaries:  {auxillaries if auxillaries else 'None'}\nCompliment:  {expression if expression else 'None'}")


#             ## checks to see if the current word has a differnt subject
#             if word.children:
#                 time.sleep(0.5)
#                 subjectextraction = [w for w in word.children if w.dep_ in ["nsubj", "nsubjpass"]]
#                 if subjectextraction:
#                     subject_modifiers = " ".join(x for x in [w.text for w in subjectextraction[0].children if (subjectextraction[0].children and w.dep_ in ["compound", "amod", "advmod"])] if x)
#                     subject = subjectextraction

#                 prep = [w for w in word.children if w.dep_ in ["prep", "mark"]]
#                 det = " ".join(x for x in [w.text for w in word.children if w.dep_ == "det"] if x)
#                 dobj = [w for w in word.children if w.dep_ == "dobj"]
#                 attributive = " ".join(x for x in [w.text for w in word.children if w.dep_ == "attr"] if x)
#                 expression = " ".join(x for x in [det, dobj[0].text if dobj else '', attributive] if x)
#                 print(f"ccomp subject: {subject if subject else 'None'}\nCompliment:  {expression if expression else 'None'}\nAttributive:  {attributive if attributive else 'None'}")
                
#                 if prep:
#                     relational = find_relation(text_doc, word)
#                 time.sleep(0.5)


#                 if not expression:
#                     time.sleep(0.5)
#                     print(f"no compliment found for the word {word.text}. Checking for ccomp or dobj children")
#                     check = [w for w in word.children if w.dep_ == "ccomp"]
#                     do = [w for w in word.children if w.dep_ == "dobj"]
#                     acomp = [w for w in word.children if w.dep_ == "acomp"]
#                     mark = [w for w in word.children if w.dep_ == "mark"]
#                     if any(child.dep_ in ["prep"] for child in word.children):
#                         print(f"you have found a preposiotn in the verb clause { child.text}")
#                         time.sleep(0.5)
#                         det = None
#                         prep = [w for w in word.children if w.dep_ in ['prep']]
                        
#                         if prep:
#                             relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])

#                         print(f"the word {child.text} is a preposition and has children")
                        
#                         dirobj = [w for w in prep[0].children if prep and prep[0].children and w.dep_ in ["pobj", "dobj", "attr"]]
#                         det = " ".join(x for x in [w.text for w in dirobj[0].children if dirobj and dirobj[0].children and w.dep_ == "det"] if x)
#                         expression = " ".join(x for x in [prep[0].text if prep else '', det, dirobj[0].text if dirobj else ''] if x)                  
#                         print(f"ccomp preposlitoin compliemnt : {expression}")
                        
#                         s_link = [w for w in prep[0].children if prep and prep[0].children and w.dep_ == "cc"] 
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)

#                     elif check:
#                         print(f"ccomp found for the word {word.text} -- extracting the clause compliment")
#                         token = check[0]
#                         aux = None
#                         request = None
#                         aux = smart_join([w.text for w in token.children if (token.children and w.dep_ in ["aux", "neg"]) ])      
#                         comp = next(x for x in check if (x.dep_ == "ccomp" and x.head.text == word.text))
#                         prep = [w for w in word.children if w.dep_ == "prep"]
#                         s_link = [w for w in token.children if w.dep_ == "cc"]
#                         bond = " ".join(x for x in [s.text for s in s_link] if x)
#                         extended = " ".join(x for x in [w.text for w in token.children if token.children and w.dep_ in ["conj"]] if x)

#                         if not comp:
#                             pass

#                         if comp.head.dep_ == "conj" and comp.text != comp.head.text:
#                             request = comp.head.text
#                         if prep:
#                             relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])
   

#                         comp_subject, clause_obj, clarifications, descriptions = clarify(text_doc, token)
#                         context = get_context(token)
             
#                         details = " ".join(x for x in [w.text for w in comp.children if w.dep_ in ["compound", "amod", "advmod"]] if x)    
#                         expression = " ".join(x for x in [request,  comp_subject.text if comp_subject else '', clause_obj.text if dobj else '', aux , comp.text if comp else '', bond, extended] if x)
#                         print(f"Clause objects: {clause_obj if clause_obj else 'None'}\nAuxillaries:  {aux if aux else 'None'}\nCompliment:  {expression if expression else 'None'}")
                    
#                     elif do:
#                         time.sleep(0.5)
#                         print(f"dobj found for the word {word.text} -- extracting the clause compliment")
#                         name = do[0]
#                         det = None
#                         s_link = [w for w in name.children if w.dep_ == "cc"]
#                         bond = " ".join(x for x in [s.text for s in s_link] if x)
#                         extended = " ".join(x for x in [w.text for w in name.children if name.children and w.dep_ in ["conj"]] if x)
#                         prep = [w for w in word.children if w.dep_ == "prep"]

#                         context = get_context(name)
#                         x = [w for w in child.children if child.children and w.dep_ == "conj"]
#                         x_prep = [w for w in x[0].children if x and x[0].children and w.dep_ == "prep"]
#                         if x_prep:
#                             relational, relational_modifiers, descriptions = find_relation(text_doc, x_prep[0])
#                         elif prep:
#                             relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])
#                         comp_subject, clause_obj, clarifications, descriptions = clarify(text_doc, child)
                        

                        
#                         if name.children:
#                             det = [n for n in name.children if n.dep_ == "det"]
#                             object_modifiers = " ".join(x for x in [w.text for w in name.children if w.dep_ in ["compound", "amod", "advmod"]] if x)
#                         expression = " ".join(x for x in [x.text for x in [det[0] if det else '', name, bond, extended]] if x)
#                         print(f"Clause objects: {name.text if name else 'None'}\nDeterminers:  {det[0].text if det else 'None'}\nCompliment:  {expression if expression else 'None'}")

#                     elif acomp:

#                         time.sleep(0.5)
#                         print(f" the word {child.text} is a acomp")
#                         s_link = [w for w in acomp[0].children if acomp[0].children and w.dep_ == "cc"] 
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                         extended = " ".join(x for x in [w.text for w in acomp[0].children if acomp[0].children and w.dep_ in ["conj"]] if x)
#                         details = " ".join(x for x in [w.text for w in child.children if child.children and w.dep_ in ["acomp", "advcomp"]] if x)
#                         context = get_context(child)
                        
#                         expression = " ".join(x for x in [child.text, bond, details, context, extended] if x)
#                         print(f"Clause objects: {acomp[0].text if acomp else 'None'}\nCompliment:  {expression if expression else 'None'}")



#             clause = None
#             clause_mod = None
#             clause_noun = None
#             if word.head.dep_ in  ["advcl", "relcl"] and word.head.children:
#                 print("fount the avbl")
#                 if word.head.children:
#                     print(f'children found for the word {word.head.text}')
#                     for child in word.head.children:
#                         if child.dep_ == 'mark':
#                             clause = child.text
#                         if child.dep_ == 'nsubj':
#                             clause_noun = child.text
#                 clause_mod = word.head.text


#             if not subject:
#                 print(f"no subject found for word {word.text} -- skipping to next word")
#                 time.sleep(0.5)
#                 continue
            
#             print(f'clause : {clause} -- subject clause :  {clause_noun} -- clause modifier : {clause_mod}')
#             conditional_charge = " ".join(x for x in [clause if clause else "", clause_noun if clause_noun else "", clause_mod if clause_mod else ""])
            
#             subject_modifiers = " ".join(x for x in [w.text for w in word.children if w.dep_ in ["compound", "amod", "advmod"] and w.pos_ not in ["PROPN"]] if x)
#             subj_articles = " ".join(x for x in [w.text for w in word.children if w.dep_ == "det"] if x)
            
#             joined_root = None
#             root_expression = None
#             root_conjunction = None
#             print(f"checking root join process")
#             print(f"root:  {word.text}")
#             print(f"subject:  {subject[0]}")
#             print(f"THE EXPRESSION BEFOE THE ROOT_EXPRESSION:  {expression}")
#             if word.text in ["'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
#                 toks = f"{" ".join(x for x in [w.text for w in subject] if x) if subject else ''}" + " " + f"{word.text}"
#                 toks = toks.split()
#                 joined_root = smart_join(toks + auxillaries)
#                 root_conjunction = word.text
#             print(f"joined root: {joined_root if joined_root else "no joined root"}\nsubject: {subject}\nauxillary tokens: {auxillaries}")
#             parts = smart_join([joined_root] if joined_root else subject + auxillaries)
#             if word.text not in ["am", "is", "are", "was", "were", "be", "been", "being", "'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
#                 root_expression = word.text
#                 expression = " ".join(x for x in [root_expression if joined_root else '', expression] if x)
            

#             ccomp_signal = " ".join(x for x in [possessive, subj_articles, parts if (subject and parts) else '', explative, word.text if (not joined_root and not root_expression ) else root_expression if not joined_root else ''] if x)
#             # ccomp_signal = " ".join(x for x in [subj_articles if subj_articles else '', joined_root if joined_root else str_sub if str_sub else '', aux if (aux and subject) else '', word.text if (subject and not joined_root) else ''] if x)
#             print(f"Final signal for ccomp proposition:  {new_signal if new_signal else 'None'}")
#             if ccomp_signal and subject:

#                 observation = observations[f"ccomp_{word.i}"] = {
#                                     "system" : "ccomp",
#                                     "signifier": ccomp_signal if ccomp_signal else None,
#                                     "expression" : expression if expression else None,
#                                     "subject_charge" : subject_modifiers if subject_modifiers else None,
#                                     "object_charge" : object_modifiers if object_modifiers else None,
#                                     "verb_charge" : verb_modifiers if verb_modifiers else None,
#                                     "compliment_charge" : complement_modifiers if complement_modifiers else None,
#                                     "comp_subject_charge" : comp_subject_modifiers if comp_subject_modifiers else None,
#                                     "conditional" : conditional_charge  if conditional_charge else None,
#                                     "relational_signal" : relational_modifiers if relational_modifiers else None,
#                                     "subject_bond" : subject_bond if subject_bond else None,
#                                     "relation" : relational if relational else None,
#                                     "extenstion" : extended_relation if extended_relation else None,
#                                     "relational_link" : extended_relation if extended_relation else None,
#                                     "bond" : bond if bond else None,
#                                     "clarifications" : clarifications if clarifications else None,
#                                     "descriptons" : descriptions if descriptions else None,
#                                     "details" : details if details else None,
#                                     "context" : context if context else None,
#                                     "modifiers" : modifiers if modifiers else None, 
#                                     "root_bond" :  root_bond if root_bond else None,
#                                     "qualifier" : qualifier if qualifier else None

#                                 }
#                 final_ccomp.append(observation)
#             #     synogmatic_axis["ccomp_signifier"] = final_ccomp
         

#         time.sleep(0.5)
#         if word.dep_ == "conj":
#             print(f"Analyzing conjunction proposition for word - {word.text} -- dependency: {word.dep_} -- head: {word.head} -- head dep: {word.head.dep_} -- lemma: {word.lemma_}")
#             print("------------------------------------------------------------------------------------------------------------------------------------------\n\n")            
            
#             articles = None
#             subject = None
#             subject_token = None
#             expression = None
#             det = None
#             dirobj = None
#             comp_subject = None
#             possessive = None
#             explative = None
#             subject_modifiers = None
#             verb_modifiers = None
#             complement_modifiers = None
#             object_modifiers = None
#             comp_subject_modifiers = None
#             verb_modifiers = None
#             relational_modifiers = None
#             subject_bond = None
#             quantifier = None
#             qualifier = None
#             freq_modifier = None
#             relational = None
#             extended_relation = None
#             details = None # stand in for complement modifiers
#             descriptions = None # was object_modifiers
#             clarifications = None # was comoplement modifiers
#             modifiers = None
#             context = None
#             bond = None
#             root_bond = None

#             subject = [w for w in word.children if w.dep_ in ["compound", "nsubj", "nsubjpass", "expl"]]
#             auxillary_tokens = [x for x in word.children if x.dep_ in ["aux", "auxpass", "neg"]]
#             auxillaries = [w.text for w in auxillary_tokens] 

#             if word.head.dep_ in ["ROOT", "conj"]:
#                 print(f"The word {word.head.text} was found in the conjunction as a root")
#                 if word.head.children:
#                     for child in word.head.children:
#                         if child.dep == "cc":
#                             print(f"the wrod {child.text} wqs found as a conjunction")
#                 s_link = [w for w in word.head.children if word.head.children and w.dep_ == "cc"] 
#                 root_bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                 time.sleep(0.5)
#                 for child in word.head.children:
#                     if child.dep_  in ["nsubj" ,"nsubjpass"]:
#                         subject = [child]
#                         s_link = [w for w in child.children if child.children and w.dep_ == "cc"]
#                         subject_bond =  " ".join(x for x in [s.text for s in s_link])

#                 print(f"subject found for the head of the conj:  {subject if subject else 'None'}")
            
#             if word.children:
#                 time.sleep(0.5)
#                 print(f"the word {word.text} has children")
#                 subjectextraction = [w for w in word.children if w.dep_ in ["nsubj", "nsubjpass"]]
#                 do_subj = None
#                 dirobj = [w for w in word.children if w.dep_ in ["dobj", "pobj"]]
                
#                 if dirobj and dirobj[0].children:
#                     do_subj = " ".join(x.text for x in [w for w in dirobj[0].children if w.dep_ in ["nsubj", "poss"]])
#                     descriptions = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["amod", "compound"]])
#                 attributives = [w.text for w in word.children if w.dep_ == "attr"]
                
#                 if subjectextraction:
#                     subject = subjectextraction
#                     details = " ".join([w.text for w in word.children if w.dep_ in ["compound", "amod", "advmod"]])
#                     expression = " ".join(x for x in[do_subj if do_subj else '', attributives[0].text if attributives else '', dirobj[0].text if dirobj else '']if x)
#                     if subject:
#                         for  subj in subject:
#                             print(f"{subj.text}")
#                     print(f"ccomp subject: {subject if subject else 'None'}\nCompliment:  {expression if expression else 'None'}")
                
                
                
#                 if not expression:
#                     time.sleep(0.5)
#                     print(f"no compliment found for the word {word.text}. Checking for ccomp or dobj children")
#                     check = [w for w in word.children if w.dep_ == "ccomp"]
#                     do = [w for w in word.children if w.dep_ == "dobj"]
#                     attr = [w for w in word.children if w.dep_ in ["attr", "xcomp"]]
#                     acomp = [w for w in word.children if w.dep_ == "acomp"]
#                     clause = [w for w in word.children if w.dep in ["relcl"]]
#                     if any(child.dep_ in ["prep"] for child in word.children):
#                         print(f"you have found a preposiotn in the verb clause { child.text}")
#                         time.sleep(0.5)
#                         det = None
#                         prep = [w for w in word.children if w.dep_ in  ['prep']]
#                         if prep:
#                             relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])

#                         print(f"the word {child.text} is a preposition and has children")
#                         det = " ".join([w.text for w in prep[0].children if prep and prep[0].children and w.dep_ == "det"])
#                         dirobj = [w for w in child.children if w.dep_ in ["pobj", "dobj", "attr"]]
#                         expression = " ".join(x for x in [prep[0].text if prep else '', det if det else '', relational if relational else ''] if x)                  
#                         print(f"ccomp preposlitoin compliemnt : {expression}")
                        
#                         s_link = [w for w in prep[0].children if prep and w.dep_ == "cc"]
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)
                    
                    
#                     elif check:
#                         print(f"ccomp found for the word {word.text} -- extracting the clause compliment")
#                         token = check[0]
#                         aux = None
#                         request = None
#                         aux = smart_join([w.text for w in token.children if (token.children and w.dep_ in ["aux", "neg"]) ])      
#                         comp = next(x for x in check if (x.dep_ == "ccomp" and x.head.text == word.text))
#                         prep = [w for w in word.children if w.dep_ == "prep"]
#                         if not comp:
#                             pass

#                         if comp.head.dep_ == "conj" and comp.text != comp.head.text:
#                             request = comp.head.text
#                         if prep:
#                             relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])
                        
#                         s_link = [w for w in token.children if token.children and w.dep_ == "cc"]
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                         comp_subject, clause_obj, clarifications, descriptions = clarify(text_doc, token)
#                         context = get_context(token)
#                         details = " ".join([w.text for w in comp.children if w.dep_ in ["compound", "amod", "advmod"]])    
#                         expression = " ".join(x for x in [request if request else '', clause_obj.text if clause_obj else '', comp_subject.text if comp_subject else '', aux if aux else '', comp.text if comp else ''] if x)
#                         print(f"Clause objects: {clause_obj if clause_obj else 'None'}\nAuxillaries:  {aux if aux else 'None'}\nCompliment:  {expression if expression else 'None'}")
                    
#                     elif do:
#                         time.sleep(0.5)
#                         print(f"dobj found for the word {word.text} -- extracting the clause compliment")
#                         name = do[0]
#                         det = None
#                         s_link = [w for w in name.children if w.dep_ == "cc"]
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                         clause = [w for w in name.children if name.children and name.dep_ == "relcl"]
#                         context = get_context(name)
#                         if name.children:
#                             det = [n for n in name.children if n.dep_ == "det"]
#                             expression = " ".join([w.text for w in name.children if w.dep_ in ["compound", "amod", "advmod"]])
#                         expression = " ".join(x.text for x in [det[0] if det else '', name] if x)
#                         print(f"Clause objects: {name.text if name else 'None'}\nDeterminers:  {det[0].text if det else 'None'}\nCompliment:  {expression if expression else 'None'}")

#                     elif acomp:

#                         time.sleep(0.5)
#                         print(f" the word {child.text} is a acomp")
#                         s_link = [w for w in acomp[0].children if acomp[0].children and w.dep_ == "cc"] 
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                         extended = " ".join(x for x in [w.text for w in acomp[0].children if acomp[0].children and w.dep_ in ["conj"]] if x)
#                         details = " ".join(x for x in [w.text for w in child.children if child.children and w.dep_ in ["acomp", "advcomp"]] if x)
#                         context = get_context(child)
                        
#                         expression = " ".join(x for x in [child.text, bond, details, context, extended] if x)
#                         print(f"Clause objects: {acomp[0].text if acomp else 'None'}\nCompliment:  {expression if expression else 'None'}")

#                     elif attr:
#                         subj_comp = None
#                         time.sleep(0.5)
#                         det = " ".join(x for x in [w.text for w in attr[0].children if (attr[0].children and w.dep_ == "det")] if x)
#                         aux = " ".join(x for x in [w.text for w in attr[0].children if (attr[0].children and w.dep_ == "aux")] if x)
#                         explative = " ".join(x for x in [w.text for w in word.children if (word.children and w.dep_ == "expl")] if x)
#                         possessives = " ".join(x for x in [w.text for w  in word.children if word.children and w.dep_ == "poss"] if x)
#                         subj = " ".join(x for x in  [w.text for w in attr[0].children if (attr[0].children and w.dep_ in ["nsubj", "nsubjpass"])] if x)
#                         s_link = [w for w in attr[0].children if attr[0].children and  w.dep_ == "cc"]
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)

#                         subj_mod = [w for w  in word.children if word.children and w.dep_ == "npadvmod"]
#                         if subj_mod and subj_mod.children:
#                             subj_comp = " ".join(w.text for w in subj_mod[0].children if subj_mod[0].children and w.dep in ["amod", "advmod"])
                        
#                         relation = " ".join(x for x in [w.text for w in attr[0].children if attr[0].children and w.dep_ in ["amod", "advmod"]] if x)
#                         qualifier = " ".join(x for x in [relation , subj_mod[0].text if subj_mod else '']  if x)

#                         expression = " ".join(x for x in [det if det else aux, possessives, attr[0].text, relation] if x)
#                         print(f"Clause objects: {attr[0].text if attr else 'None'}\nDeterminers:  {det if det else 'None'}\nAuxillaries:  {aux if aux else 'None'}\nCompliment:  {expression if expression else 'None'}")

#                     elif clause:
#                         print(f"clause found in the word {clause[0].text}")
#                         time.sleep(0.5)
#                         print(f"the word {clause[0].text} is a ccomp and has children")
#                         prep = [w for w in clause[0].children if clause[0].children and w.dep_ == "prep"]
#                         det = [w for w in clause[0].children if w.dep_ == "det"]
#                         attributive = [w for w in clause[0].children if w.dep_ == "attr"]
#                         comps = [w for w in clause[0].children if w.dep_ in ["acomp"]]
#                         aux = smart_join([w for w in clause[0].children if w.dep_ in ["aux", "auxpass", "neg"]])
#                         details = " ".join(x for x in [w.text for w in clause[0].children if w.dep_ in ["amod", "compound"]] if x)
#                         s_link = [w for w in clause[0].children if w.dep_ == "cc"]
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                         extend = " ".join(x for x in [w.text for w in s_link[0].children if s_link and s_link[0].children and w.dep_ == "conj"])

#                         comp_subject, clause_obj, clarifications, descriptions = clarify(text_doc, clause[0])
#                         if clause[0].dep_ == "ccomp":
#                             expression = " ".join(x for x in [comp_subject.text if comp_subject else '', aux if aux else '', child.text, comps[0].text if comps else '', clause_obj.text if clause_obj else '', bond, extend] if x)
#                         if child.dep_ == "relcl":
#                             expression = " ".join(x for x in [comp_subject.text if comp_subject else '', clause[0].text, clause_obj.text if clause_obj else '', bond, extend] if x)

#                         if prep:
#                             relational, relational_modifiers, descriptions = find_relation(text_doc, child)


#                         context = get_context(child)
#                         print(f"Clause objects: {clause_obj.text if clause_obj else 'None'}\nDeterminers:  {det[0].text if det else 'None'}\nAuxillaries:  {aux if aux else 'None'}\nCompliment:  {expression if expression else 'None'}")
#                         break

#             time.sleep(0.5)
#             if word.children:
#                 print(f"the word {word.text} has children")
#                 print("I'm not sure what this is checking for. Analyze if it is necessary")
#                 for child in word.children:
#                     if child.dep_ in ["acomp", "amod", "advmod"]:
#                         expression = child.text.strip()
#             parts = None
#             # if subject:
#             #     auxillaries = [w.text for w in word.children if w.dep_ in ["aux", "auxpass", "neg"]]
#             # aux = smart_join(subject + auxillaries) if len(auxillaries) > 1 else "".join(auxillaries)  

#             if not subject:
#                 print(f"no subject found for the word {word.text} -- checking the head of the conj for a subject")
#                 if word.head.children:
#                     for child in word.head.children:
#                         if child.dep_ == "nsubj":
#                             subject = [child]
#                             subject_modifiers = " ".join([w.text for w in child.children if w.dep_ in ["compound", "amod", "advmod"]])               
                 
#             if not subject:
#                 print("No subject found")
#                 continue
#             if not auxillaries:
#                 auxillaries  = []

                 
#             subject_modifiers = " ".join(x for x in [w.text for w in word.children if (not subject_modifiers and w.dep_ in ["compound", "amod", "advmod"])]if x)
#             verb_modifiers = " ".join(x for x in[w.text for w in word.children if w.dep_ in ["advmod", "amod"]] if x)
            
#             print(f"subject found for the head of the conj:  {subject if subject else 'None'}")
#             joined_root = None
#             root_expression = None
#             root_conjunction = None
#             print(f"checking root join process")
#             print(f"root:  {word.text}")
#             print(f"subject:  {subject[0]}")
#             print(f"THE EXPRESSION BEFOE THE ROOT_EXPRESSION:  {expression}")
#             if word.text in ["'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
#                 toks = f"{" ".join(x for x in [w.text for w in subject] if x) if subject else ''}" + " " + f"{word.text}"
#                 toks = toks.split()
#                 joined_root = smart_join(toks + auxillaries)
#                 root_conjunction = word.text
#             print(f"joined root: {joined_root if joined_root else "no joined root"}\nsubject: {subject}\nauxillary tokens: {auxillaries}")
#             parts = smart_join([joined_root] if joined_root else subject + auxillaries)
#             if word.text not in ["am", "is", "are", "was", "were", "be", "been", "being", "'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
#                 root_expression = word.text
#                 expression = " ".join(x for x in [root_expression if joined_root else '', expression] if x)
#             print(f"JOINED ROOT FOR CONJ:  {joined_root}")
#             conj_signal = " ".join(x for x in [parts if parts else '', word.text if (not joined_root and not root_expression ) else root_expression if not joined_root else ''] if x)
#             time.sleep(0.5)
#             print(f"Final signal for conj proposition:  {comp_signal if comp_signal else 'None'}")
#             if conj_signal and subject:

#                 observation = observations[f"ccomp_{word.i}"] = {
#                                     "system" : "conj",
#                                     "signifier": conj_signal if conj_signal else None,
#                                     "expression" : expression if expression else None,
#                                     "subject_charge" : subject_modifiers if subject_modifiers else None,
#                                     "object_charge" : object_modifiers if object_modifiers else None,
#                                     "verb_charge" : verb_modifiers if verb_modifiers else None,
#                                     "compliment_charge" : complement_modifiers if complement_modifiers else None,
#                                     "comp_subject_charge" : comp_subject_modifiers if comp_subject_modifiers else None,
#                                     "relational_signal" : relational_modifiers if relational_modifiers else None,
#                                     "subject_bond" : subject_bond if subject_bond else None,
#                                     "relation" : relational if relational else None,
#                                     "relational_link" : extended_relation if extended_relation else None,
#                                     "bond" : bond if bond else None,
#                                     "clarifications" : clarifications if clarifications else None,
#                                     "descriptons" : descriptions if descriptions else None,
#                                     "details" : details if details else None,
#                                     "context" : context if context else None,
#                                     "modifiers" : modifiers if modifiers else None, 
#                                     "root_bond" :  root_bond if root_bond else None
#                                 }

#                 final_conj.append(observation)
   
#         if word.dep_ in ["relcl"]:
#             print(f"Analyzing relative clause proposition for word - {word.text} -- dependency: {word.dep_} -- head: {word.head} -- head dep: {word.head.dep_} -- lemma: {word.lemma_}")
#             print("------------------------------------------------------------------------------------------------------------------------------------------\n\n")            
            
#             articles = None
#             subject = None
#             subject_token = None
#             expression = None
#             det = None
#             dirobj = None
#             comp_subject = None
#             possessive = None
#             explative = None
#             subject_modifiers = None
#             verb_modifiers = None
#             complement_modifiers = None
#             object_modifiers = None
#             comp_subject_modifiers = None
#             verb_modifiers = None
#             relational_modifiers = None
#             subject_bond = None
#             quantifier = None
#             qualifier = None
#             freq_modifier = None
#             relational = None
#             extended_relation = None
#             details = None # stand in for complement modifiers
#             descriptions = None # was object_modifiers
#             clarifications = None # was comoplement modifiers
#             modifiers = None
#             context = None
#             bond = None
#             root_bond = None

#             subject = [w for w in word.children if w.dep_ in ["compound", "nsubj", "nsubjpass", "expl"]]
#             auxillary_tokens = [x for x in word.children if x.dep_ in ["aux", "auxpass", "neg"]]
#             auxillaries = [w.text for w in auxillary_tokens] 

#             if word.head.dep_ in ["ROOT", "conj"]:# and word.text.lower() in BE_VERBS:
#                 time.sleep(0.5)
#                 for child in word.head.children:
#                     if child.dep_  in ["nsubj" ,"nsubjpass"]:
#                         subject = [child]
#                         s_link = [w for w in child.children if w == "cc"]
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                 print(f"subject found for the head of the conj:  {subject if subject else 'None'}")

                
            
#             if word.children:
#                 time.sleep(0.5)
#                 print(f"the word {word.text} has children")
#                 subjectextraction = [w for w in word.children if w.dep_ in ["nsubj", "nsubjpass"]]
#                 do_subj = None
#                 dirobj = [w for w in word.children if w.dep_ in ["dobj", "pobj"]]
                
#                 if dirobj and dirobj[0].children:
#                     do_subj = " ".join(x for x in [x.text for x in [w for w in dirobj[0].children if w.dep_ in ["nsubj", "poss"]]] if x)
#                     descriptions = " ".join(x for x in [w.text for w in dirobj[0].children if w.dep_ in ["amod", "compound"]] if x)
#                 attributives = [w.text for w in word.children if w.dep_ == "attr"]
                
#                 if subjectextraction:
#                     subject = subjectextraction
#                     details = " ".join(x for x in [w.text for w in word.children if w.dep_ in ["compound", "amod", "advmod"]] if x)
#                     expression = " ".join(x for x in[do_subj if do_subj else '', attributives[0].text if attributives else '', dirobj[0].text if dirobj else '']if x)
                    
#                     if subject:
#                         for  subj in subject:
#                             print(f"{subj.text}")
#                     print(f"ccomp subject: {subject if subject else 'None'}\nCompliment:  {expression if expression else 'None'}")
                
#                 if word.head.dep_ in ["dobj", "pobj"] and not expression:
#                     det = " ".join(x for x in [w.text for w in word.head.children if word.head.children and w.dep_ == "det"] if x)
#                     subj = " ".join(x for x in[w.text for w in word.head.children if word.head.children and w.dep_ in ["nsubj", "nsubjpass"]] if x)
#                     details = " ".join(x for x in [w.text for w in word.children if word.children and w.dep_ in ["npadvmod", "advmod", "amod"]] if x)
#                     link = [w for w in word.head.children if word.head.children and w.dep_ == "cc"]
#                     bond = " ".join(x for x in [w.text for w in link] if x)
#                     extend = " ".join(x for x in [w.text for w in link[0].children if link[0].children and w.dep == "conj"] if x)
#                     expression = " ".join(x for x in[subj, det, word.head.text, bond, extend] if x)

                
#                 if not expression:
#                     time.sleep(0.5)
#                     print(f"no compliment found for the word {word.text}. Checking for ccomp or dobj children")
#                     check = [w for w in word.children if w.dep_ == "ccomp"]
#                     do = [w for w in word.children if w.dep_ in ["dobj", "pobj"]]
#                     attr = [w for w in word.children if w.dep_ in ["attr", "xcomp"]]
#                     acomp = [w for w in word.children if w.dep_ == "acomp"]
#                     clause = [w for w in word.children if w.dep_ in ["relcl"]]
#                     if any(child.dep_ in ["prep", "mark"] for child in word.children):
#                         det = None
#                         prep = [w for w in word.children if w.dep_ in ["prep", "mark"]]
#                         dirobj = [w for w in prep[0].children if prep and prep[0].children and w.dep_ in ["pobj", "dobj", "attr"]]
#                         relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])
                        
#                         if dirobj and dirobj[0].children:
#                             det = " ".join(x for x in [w.text for w in dirobj[0].children if w.dep_ == "det"] if x)
#                             object_modifiers = " ".join(x for x in[w.text for w in dirobj[0].children if w.dep_ in ["amod", "compound"] and not w.pos_ in ["PROPN"]] if x)
#                             possessive = " ".join(x for x in [w.text for w in dirobj[0].children if w.dep_ in ["poss"]] if x)
                        
#                         print(f"the possiseve should be set to 'my' -- {possessive}")
#                         context = get_context(prep[0])
#                         expression = " ".join(x for x in [det, possessive, dirobj[0].text if dirobj else ''] if x)
                        
#                         s_link = [w for w in prep[0].children if prep and prep[0].children and w.dep_ == "cc"]  
#                         bond = " ".join(x for x in [s.text for s in s_link] if x)

#                         if not relational:
#                             relational = prep[0]

#                     elif check:
#                         print(f"ccomp found for the word {word.text} -- extracting the clause compliment")
#                         token = check[0]
#                         aux = None
#                         request = None
#                         aux = smart_join([w.text for w in token.children if (token.children and w.dep_ in ["aux", "neg"]) ])      
#                         comp = next(x for x in check if (x.dep_ == "ccomp" and x.head.text == word.text))
#                         prep = [w for w in word.children if w.dep_ == "prep"]
#                         link = [w for w in name.children if name.children and name.children and w.dep_ == "cc"]
#                         bond = " ".join(x for x in  [w.text for w in link] if x)
#                         extend = " ".join(x for x in [w.text for w in link[0].children if link and link [0].children and w.dep_ == "conj"] if x)
#                         if not comp:
#                             pass

#                         if comp.head.dep_ == "conj" and comp.text != comp.head.text:
#                             request = comp.head.text
#                         if prep:
#                             relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])
                        
#                         comp_subject, clause_obj, clarifications, descriptions = clarify(text_doc, token)
#                         context = get_context(token)
                        
#                         details = " ".join(x for x in[w.text for w in comp.children if w.dep_ in ["compound", "amod", "advmod"]] if x)    
#                         expression = " ".join(x for x in [request, clause_obj.text if clause_obj else '', comp_subject.text if comp_subject else '', aux, comp.text if comp else '', bond, extend] if x)
#                         print(f"Clause objects: {clause_obj if clause_obj else 'None'}\nAuxillaries:  {aux if aux else 'None'}\nCompliment:  {expression if expression else 'None'}")
                    
#                     elif do:
#                         time.sleep(0.5)
#                         print(f"dobj found for the word {word.text} -- extracting the clause compliment")
#                         name = do[0]
#                         det = None
#                         extend = None
#                         sub = " ".join(x for x in [w.text for w in name.children if name.children and w.dep_ in ["nsubj", "nsubjpass", "compound"]] if x)
#                         link = [w for w in name.children if name.children and name.children and w.dep_ == "cc"]
#                         bond = " ".join(x for x in  [w.text for w in link] if x)
#                         if link:
#                             extend = " ".join(x for x in [w.text for w in link[0].children if link and link [0].children and w.dep_ == "conj"] if x)
#                         context = get_context(name)
                        
#                         if name.children:
#                             det = [n for n in name.children if n.dep_ == "det"]
#                             descriptions = " ".join([w.text for w in name.children if w.dep_ in ["compound", "amod", "advmod"]])
#                             details = " ".join(w.text for w in name.children if w.dep_ in ["npadvmod", "compound"])
#                         expression = " ".join(x.text for x in [subj, det[0] if det else '', name, bond, extend if extend else ''] if x)
#                         print(f"Clause objects: {name.text if name else 'None'}\nDeterminers:  {det[0].text if det else 'None'}\nCompliment:  {expression if expression else 'None'}")


#                     if acomp:
#                         time.sleep(0.5)
#                         print(f" the word {child.text} is a acomp")
#                         s_link = [w for w in acomp[0].children if acomp[0].children and w.dep_ == "cc"] 
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                         extended = " ".join(x for x in [w.text for w in acomp[0].children if acomp[0].children and w.dep_ in ["conj"]] if x)
#                         details = " ".join(x for x in [w.text for w in child.children if child.children and w.dep_ in ["acomp", "advcomp"]] if x)
#                         context = get_context(child)
                        
#                         expression = " ".join(x for x in [child.text, bond, details, context, extended] if x)
#                         print(f"Clause objects: {acomp[0].text if acomp else 'None'}\nCompliment:  {expression if expression else 'None'}")

#                     elif attr:
#                         subj_comp = None
#                         time.sleep(0.5)
#                         det = " ".join([w.text for w in attr[0].children if (attr[0].children and w.dep_ == "det")])
#                         aux = " ".join(w.text for w in attr[0].children if (attr[0].children and w.dep_ == "aux"))
#                         explative = " ".join(w.text for w in word.children if (word.children and w.dep_ == "expl"))
#                         possessives = " ".join(w.text for w  in word.children if word.children and w.dep_ == "poss")
#                         subj = " ".join(w.text for w in attr[0].children if (attr[0].children and w.dep_ in ["nsubj", "nsubjpass"]))
#                         subj_mod = [w for w  in word.children if word.children and w.dep_ == "npadvmod"]
#                         if subj_mod and subj_mod.children:
#                             subj_comp = " ".join(w.text for w in subj_mod[0].children if subj_mod[0].children and w.dep in ["amod", "advmod"])
#                         relation = " ".join(w.text for w in attr[0].children if attr[0].children and w.dep_ in ["amod", "advmod"])
#                         qualifier = " ".join([relation if relation else '', subj_mod[0].text if subj_mod else ''])
#                         print(f"{explative}")
#                         expression = " ".join(x for x in [det if det else aux if aux else '', possessives  if possessives else '', attr[0].text, relation if relation else ''] if x)
#                         print(f"Clause objects: {child.text if child else 'None'}\nDeterminers:  {det if det else 'None'}\nAuxillaries:  {aux if aux else 'None'}\nCompliment:  {expression if expression else 'None'}")
  

#             time.sleep(0.5)
#             if word.children:
#                 print(f"the word {word.text} has children")
#                 print("I'm not sure what this is checking for. Analyze if it is necessary")
#                 for child in word.children:
#                     if child.dep_ in ["acomp", "amod", "advmod"]:
#                         expression = child.text.strip()
#             parts = None
#             if subject:
#                 auxillaries = [w.text for w in word.children if w.dep_ in ["aux", "auxpass", "neg"]]
#                 aux = smart_join(subject + auxillaries) if len(auxillaries) > 1 else "".join(auxillaries)  

#             if not subject:
#                 print(f"no subject found for the word {word.text} -- checking the head of the conj for a subject")
#                 if word.head.children:
#                     for child in word.head.children:
#                         if child.dep_ == "nsubj":
#                             subject = [child]
#                             subject_modifiers = " ".join([w.text for w in child.children if w.dep_ in ["compound", "amod", "advmod"]])               
#                             print(f"subject found for the head of the conj:  {subject if subject else 'None'}")
            
            
#             if not subject:
#                 print("No subject found")
#                 continue
#             if not auxillaries:
#                 auxillaries  = []

#             subject_modifiers = " ".join(x for x in [w.text for w in word.children if (not subject_modifiers and w.dep_ in ["compound", "amod", "advmod"])] if x)
#             verb_modifiers = " ".join(x for x in [w.text for w in word.children if w.dep_ in ["advmod", "amod"]] if x)

#             joined_root = None
#             root_expression = None
#             root_conjunction = None
#             print(f"checking root join process")
#             print(f"root:  {word.text}")
#             print(f"subject:  {subject[0]}")
#             print(f"THE EXPRESSION BEFOE THE ROOT_EXPRESSION:  {expression}")
#             if word.text in ["'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
#                 toks = f"{" ".join(subject) if subject else ''}" + " " + f"{word.text}"
#                 toks = toks.split()
#                 joined_root = smart_join(toks + auxillaries)
#                 root_conjunction = word.text
#             print(f"joined root: {joined_root if joined_root else "no joined root"}\nsubject: {subject}\nauxillary tokens: {auxillaries}")
#             parts = smart_join([joined_root] if joined_root else subject + auxillaries)
#             if word.text not in ["am", "is", "are", "was", "were", "be", "been", "being", "'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
#                 root_expression = word.text
#                 expression = " ".join(x for x in [root_expression if joined_root else '', expression] if x)
#             print(f"JOINED ROOT FOR RELCL:   {joined_root}")

#             time.sleep(0.5)
#             relcl_signal = " ".join(x for x in [parts if parts else '', word.text if not  joined_root else ''] if x)

#             print(f"Final signal for conj proposition:  {relcl_signal if relcl_signal else 'None'}")
#             if relcl_signal and subject:

#                 observation = observations[f"relcl{word.i}"] = {
#                                     "system" : "relcl",
#                                     "signifier": relcl_signal if relcl_signal else None,
#                                     "expression" : expression if expression else None,
#                                     "subject_charge" : subject_modifiers if subject_modifiers else None,
#                                     "object_charge" : object_modifiers if object_modifiers else None,
#                                     "verb_charge" : verb_modifiers if verb_modifiers else None,
#                                     "compliment_charge" : complement_modifiers if complement_modifiers else None,
#                                     "comp_subject_charge" : comp_subject_modifiers if comp_subject_modifiers else None,
#                                     "relational_signal" : relational_modifiers if relational_modifiers else None,
#                                     "subject_bond" : subject_bond if subject_bond else None,
#                                     "relation" : relational if relational else None,
#                                     "relational_link" : extended_relation if extended_relation else None,
#                                     "bond" : bond if bond else None,
#                                     "clarifications" : clarifications if clarifications else None,
#                                     "descriptons" : descriptions if descriptions else None,
#                                     "details" : details if details else None,
#                                     "context" : context if context else None,
#                                     "modifiers" : modifiers if modifiers else None, 
#                                     "root_bond" :  root_bond if root_bond else None
#                                 }

#                 final_rel.append(observation)




#         if word.dep_ in ["advcl"]:
#             print(f"Analyzing adverb_clause proposition for word - {word.text} -- dependency: {word.dep_} -- head: {word.head} -- head dep: {word.head.dep_} -- lemma: {word.lemma_}")
#             print("------------------------------------------------------------------------------------------------------------------------------------------\n\n")            
            
#             articles = None
#             subject = None
#             subject_token = None
#             expression = None
#             det = None
#             dirobj = None
#             comp_subject = None
#             possessive = None
#             explative = None
#             subject_modifiers = None
#             verb_modifiers = None
#             complement_modifiers = None
#             object_modifiers = None
#             comp_subject_modifiers = None
#             verb_modifiers = None
#             relational_modifiers = None
#             subject_bond = None
#             quantifier = None
#             qualifier = None
#             freq_modifier = None
#             relational = None
#             extended_relation = None
#             details = None # stand in for complement modifiers
#             descriptions = None # was object_modifiers
#             clarifications = None # was comoplement modifiers
#             modifiers = None
#             context = None
#             bond = None
#             root_bond = None


#             subject = [w for w in word.children if w.dep_ in ["compound", "nsubj", "nsubjpass"]]
#             auxillary_tokens = [x for x in word.children if x.dep_ in ["aux", "auxpass", "neg"]]
#             auxillaries = [w.text for w in auxillary_tokens] 

#             if word.head.dep_ in ["ROOT", "conj"] and not subject:# and word.text.lower() in BE_VERBS:
#                 time.sleep(0.5)
#                 for child in word.head.children:
#                     if child.dep_  in ["nsubj" ,"nsubjpass"]:
#                         subject = [child]
#                         s_link = [w for w in child.children if w == "cc"]
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                 print(f"subject found for the head of the conj:  {subject if subject else 'None'}")

                
            
#             if word.children:
#                 time.sleep(0.5)
#                 print(f"the word {word.text} has children")
#                 subjectextraction = [w for w in word.children if w.dep_ in ["nsubj", "nsubjpass"]]
#                 do_subj = None
#                 dirobj = [w for w in word.children if w.dep_ in ["dobj", "pobj"]]
                
#                 if dirobj and dirobj[0].children:
#                     do_subj = " ".join(x.text for x in [w for w in dirobj[0].children if w.dep_ in ["nsubj", "poss"]])
#                     descriptions = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["amod", "compound"]])
#                 attributives = [w.text for w in word.children if w.dep_ == "attr"]
                
#                 if subjectextraction:
#                     subject = subjectextraction
#                     details = " ".join([w.text for w in word.children if w.dep_ in ["compound", "amod", "advmod"]])
#                     expression = " ".join(x for x in[do_subj if do_subj else '', attributives[0].text if attributives else '', dirobj[0].text if dirobj else '']if x)
#                 if subject:
#                     for  subj in subject:
#                         print(f"{subj.text}")
#                 print(f"ccomp subject: {subject if subject else 'None'}\nCompliment:  {expression if expression else 'None'}")
            
#                 if word.head.dep_ in ["dobj", "pobj"] and not expression:
#                     det = " ".join([w.text for w in word.head.children if word.head.children and w.dep_ == "det"])
#                     subj = " ".join([w.text for w in word.head.children if word.head.children and w.dep_ in ["nsubj", "nsubjpass"]])
#                     details = " ".join([w.text for w in word.children if word.children and w.dep_ in ["npadvmod", "advmod", "amod"]])
#                     expression = " ".join([subj if subj else '', det if det else '', word.head.text])

#                     link = " ".join([w.text for w in word.children if word.children and w.dep_ == "cc"])
                
#                 if not expression:
#                     time.sleep(0.5)
#                     print(f"no compliment found for the word {word.text}. Checking for ccomp or dobj children")
#                     check = [w for w in word.children if w.dep_ == "ccomp"]
#                     do = [w for w in word.children if w.dep_ in ["dobj", "pobj"]]
#                     attr = [w for w in word.children if w.dep_ in ["attr", "xcomp"]]
#                     acomp = [w for w in word.children if w.dep_ == "acomp"]
#                     clause = [w for w in word.children if w.dep_ in ["relcl"]]
#                     if any(child.dep_ in ["prep", "mark"] for child in word.children):
#                         det = None
#                         prep = [w for w in word.children if w.dep_ in ["prep", "mark"]]
#                         dirobj = [w for w in prep[0].children if prep and prep[0].children and w.dep_ in ["pobj", "dobj", "attr"]]
#                         relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])
                        
#                         if dirobj and dirobj[0].children:
#                             det = " ".join([w.text for w in dirobj[0].children if w.dep_ == "det"])
#                             object_modifiers = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["amod", "compound"] and not w.pos_ in ["PROPN"]])
#                             possessive = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["poss"]])
                        
#                         print(f"the possiseve should be set to 'my' -- {possessive}")
#                         context = get_context(prep[0])
#                         expression = " ".join(x for x in [det if det else '', possessive if possessive else '', dirobj[0].text if dirobj else ''] if x)
#                         s_link = [w for w in prep[0].children if prep and prep[0].children and w.dep_ == "cc"] 
#                         bond = " ".join(x for x in [s.text for s in s_link] if x)

#                         if not relational:
#                             relational = prep[0]
              
#                         print(f"advcl preposlitoin compliemnt : {expression}")
#                         # qualifier = [w for w in freq_modifier if (freq_modifier and freq_modifier.children and freq_modifier[0].text in ["npadvmod", "nummod"]) or w.child for w in freq_modifier.children.child if (freq_modifier and freq_modifier.children and freq_modifier.children.child and w.child.dep_ in ["advmod", "amod"])]
#                     elif check:
#                         print(f"ccomp found for the word {word.text} -- extracting the clause compliment")
#                         token = check[0]
#                         aux = None
#                         request = None
#                         aux = smart_join([w.text for w in token.children if (token.children and w.dep_ in ["aux", "neg"]) ])      
#                         comp = next(x for x in check if (x.dep_ == "ccomp" and x.head.text == word.text))
#                         prep = [w for w in token.children if token.children and w.dep_ == "prep"]
#                         if not comp:
#                             pass

#                         if comp.head.dep_ == "conj" and comp.text != comp.head.text:
#                             request = comp.head.text
#                         if prep:
#                             relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])
                        
#                         link = " ".join([w.text for w in token.children if token and token.children and w.dep_ == "cc"])
#                         comp_subject, clause_obj, clarifications, descriptions = clarify(text_doc, token)
#                         context = get_context(token)
#                         details = " ".join([w.text for w in comp.children if w.dep_ in ["compound", "amod", "advmod"]])    
#                         expression = " ".join(x for x in [request if request else '', clause_obj.text if clause_obj else '', comp_subject.text if comp_subject else '', aux if aux else '', comp.text if comp else ''] if x)
#                         print(f"Clause objects: {clause_obj if clause_obj else 'None'}\nAuxillaries:  {aux if aux else 'None'}\nCompliment:  {expression if expression else 'None'}")
                    
#                     elif do:
#                         time.sleep(0.5)
#                         print(f"dobj found for the word {word.text} -- extracting the clause compliment")
#                         name = do[0]
#                         det = None
#                         sub = " ".join(w.text for w in name.children if name.children and w.dep_ in ["nsubj", "nsubjpass", "compound"])
#                         s_link = [w for w in do[0].children if do[0].children and w.dep_ == "cc"] 
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                         extended = " ".join(x for x in [w.text for w in acomp[0].children if acomp[0].children and w.dep_ in ["conj"]] if x)
#                         context = get_context(name)
                        
#                         if name.children:
#                             det = [n for n in name.children if n.dep_ == "det"]
#                             descriptions = " ".join(x for x in [w.text for w in name.children if w.dep_ in ["compound", "amod", "advmod"]] if x)
#                             details = " ".join(x for x in [w.text for w in name.children if w.dep_ in ["npadvmod", "compound"]] if x)
#                         expression = " ".join(x.text for x in [subj if subj else '', det[0] if det else '', name, bond, extend] if x)
#                         print(f"Clause objects: {name.text if name else 'None'}\nDeterminers:  {det[0].text if det else 'None'}\nCompliment:  {expression if expression else 'None'}")



#                     elif acomp:
#                         time.sleep(0.5)
#                         print(f" the word {child.text} is a acomp")
#                         s_link = [w for w in acomp[0].children if acomp[0].children and w.dep_ == "cc"] 
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                         extended = " ".join(x for x in [w.text for w in acomp[0].children if acomp[0].children and w.dep_ in ["conj"]] if x)
#                         details = " ".join(x for x in [w.text for w in child.children if child.children and w.dep_ in ["acomp", "advcomp"]] if x)
#                         context = get_context(child)
                        
#                         expression = " ".join(x for x in [child.text, bond, details, context, extended] if x)
#                         print(f"Clause objects: {acomp[0].text if acomp else 'None'}\nCompliment:  {expression if expression else 'None'}")

#                     elif attr:
#                         subj_comp = None
#                         time.sleep(0.5)
#                         det = " ".join(x for x in [w.text for w in attr[0].children if (attr[0].children and w.dep_ == "det")] if x)
#                         aux = " ".join(x for x in [w.text for w in attr[0].children if (attr[0].children and w.dep_ == "aux")] if x)
#                         explative = " ".join(x for x in [w.text for w in word.children if (word.children and w.dep_ == "expl")] if x)
#                         possessives = " ".join(x for x in [w.text for w  in word.children if word.children and w.dep_ == "poss"] if x)
#                         subj = " ".join(x for x in [w.text for w in attr[0].children if (attr[0].children and w.dep_ in ["nsubj", "nsubjpass"])] if x)
                        
#                         subj_mod = [w for w  in word.children if word.children and w.dep_ == "npadvmod"]
#                         s_link = [w for w in attr[0].children if attr[0].children and w.dep_ == "cc"] 
#                         bond =  " ".join(x for x in [s.text for s in s_link] if x)
#                         extended = " ".join(x for x in [w.text for w in acomp[0].children if acomp[0].children and w.dep_ in ["conj"]] if x)
                        
#                         if subj_mod and subj_mod.children:
#                             subj_comp = " ".join(x for x in [w.text for w in subj_mod[0].children if subj_mod[0].children and w.dep in ["amod", "advmod"]])
                        
#                         relation = " ".join(x for x in [w.text for w in attr[0].children if attr[0].children and w.dep_ in ["amod", "advmod"]] if x)
#                         qualifier = " ".join(x for x in[relation if relation else '', subj_mod[0].text if subj_mod else ''] if x)
#                         expression = " ".join(x for x in [det if det else aux if aux else '', possessives  if possessives else '', attr[0].text, relation if relation else '', bond, extend] if x)
#                         print(f"Clause objects: {child.text if child else 'None'}\nDeterminers:  {det if det else 'None'}\nAuxillaries:  {aux if aux else 'None'}\nCompliment:  {expression if expression else 'None'}")
  

#             time.sleep(0.5)
#             if word.children and not expression:
#                 print(f"the word {word.text} has children")
#                 print("I'm not sure what this is checking for. Analyze if it is necessary")
#                 for child in word.children:
#                     if child.dep_ in ["acomp", "amod", "advmod"]:
#                         expression = child.text.strip()
#             parts = None
#             if subject:
#                 auxillaries = [w.text for w in word.children if w.dep_ in ["aux", "auxpass", "neg"]]
#                 aux = smart_join(subject + auxillaries) if len(auxillaries) > 1 else "".join(auxillaries)  

#             if not subject:
#                 print(f"no subject found for the word {word.text} -- checking the head of the conj for a subject")
#                 if word.head.children:
#                     for child in word.head.children:
#                         if child.dep_ == "nsubj":
#                             subject = [child]
#                             subject_modifiers = " ".join([w.text for w in child.children if w.dep_ in ["compound", "amod", "advmod"]])               
#                             print(f"subject found for the head of the conj:  {subject if subject else 'None'}")

#             if not subject:
#                 print("No subject found")
#                 continue
#             joined_root = None
#             root_expression = None
#             root_conjunction = None
#             print(f"checking root join process")
#             print(f"root:  {word.text}")
#             print(f"subject:  {subject[0]}")
#             print(f"THE EXPRESSION BEFOE THE ROOT_EXPRESSION:  {expression}")
#             if word.text in ["'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
#                 toks = f"{" ".join(x for x in [w.text for w in subject] if x) if subject else ''}" + " " + f"{word.text}"
#                 toks = toks.split()
#                 joined_root = smart_join(toks + auxillaries)
#                 root_conjunction = word.text
#             print(f"joined root: {joined_root if joined_root else "no joined root"}\nsubject: {subject}\nauxillary tokens: {auxillaries}")
 
#             if not auxillaries:
#                 auxillaries  = []

#             if word.text not in ["am", "is", "are", "was", "were", "be", "been", "being", "'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
#                 root_expression = word.text
#                 expression = " ".join(x for x in [root_expression if joined_root else '', expression] if x)
#             parts = smart_join([joined_root] if joined_root else subject + auxillaries)
#             time.sleep(0.5)
#             subject_modifiers = " ".join([w.text for w in word.children if (not subject_modifiers and w.dep_ in ["compound", "amod", "advmod"])])
#             verb_modifiers = " ".join([w.text for w in word.children if w.dep_ in ["advmod", "amod"]])
#             adv_signal = " ".join(x for x in [parts if parts else '', word.text if (not joined_root and not root_expression ) else root_expression if not joined_root else ''] if x)
#             print(f"Final signal for conj proposition:  {adv_signal if adv_signal else 'None'}")
#             if adv_signal and subject:

#                 observation = observations[f"advcl{word.i}"] = {
#                                     "system" : "conj",
#                                     "signifier": adv_signal if adv_signal else None,
#                                     "expression" : expression if expression else None,
#                                     "subject_charge" : subject_modifiers if subject_modifiers else None,
#                                     "object_charge" : object_modifiers if object_modifiers else None,
#                                     "verb_charge" : verb_modifiers if verb_modifiers else None,
#                                     "compliment_charge" : complement_modifiers if complement_modifiers else None,
#                                     "comp_subject_charge" : comp_subject_modifiers if comp_subject_modifiers else None,
#                                     "relational_signal" : relational_modifiers if relational_modifiers else None,
#                                     "subject_bond" : subject_bond if subject_bond else None,
#                                     "relation" : relational if relational else None,
#                                     "relational_link" : extended_relation if extended_relation else None,
#                                     "bond" : bond if bond else None,
#                                     "clarifications" : clarifications if clarifications else None,
#                                     "descriptons" : descriptions if descriptions else None,
#                                     "details" : details if details else None,
#                                     "context" : context if context else None,
#                                     "modifiers" : modifiers if modifiers else None, 
#                                     "root_bond" :  root_bond if root_bond else None
#                                 }
#                 print(f"final observation for advcl:\n{observation}")
#                 final_adv.append(observation)
#                 print(f"checking the final adv list:\n{final_adv}")
    
#     all_findings.append(final_root)
#     all_findings.append(final_conj)
#     all_findings.append(final_ccomp)
#     all_findings.append(final_rel)
#     all_findings.append(final_adv)
#     complete = [f for f in all_findings if f]
#     return all_findings, complete

 
    # semiotic_dimensions.append(synogmatic_axis)


