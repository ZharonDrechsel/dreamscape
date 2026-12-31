#!/usr/bin/selfenv python3
# -*- coding: utf-8 -*-

# dependency and associtation model
## Zharon Drechesel
## 2026-10-11
# NLP Developement
# v. 1.0.0

import re
import nltk
import spacy
import time
import vocabulary as vocab


## ================================================================================
#                        COMPONENTS AND DATA STRUCTURES
## ================================================================================

CLITICS = ("'", "’") # For join management
BE_VERBS = {"be", "am", "is", "are", "was", "were", "been", "being", "have"}

Frequency = ["never", "rarely", "seldom", "infrequently", "eventually", "briefly", "sometimes", "often", "frequently", "regularly",  "always"]




def root_syngomatics(text_doc, word):

    articles = None
    subject = None
    subject_token = None
    expression = None
    det = None
    dirobj = None
    comp_subject = None
    possessive = None
    explative = None
    subject_modifiers = None
    verb_modifiers = None
    complement_modifiers = None
    object_modifiers = None
    comp_subject_modifiers = None
    verb_modifiers = None
    relational_modifiers = None
    subject_bond = None
    quantifier = None
    qualifier = None
    freq_modifier = None
    relational = None
    extended_relation = None
    details = None # stand in for complement modifiers
    descriptions = None # was object_modifiers
    clarifications = None # was comoplement modifiers
    modifiers = None
    context = None
    bond = None
    root_bond = None



    print(f"Analyzing root proposition for word - {word.text} -- dependency: {word.dep_} -- head: {word.head} -- head dep: {word.head.dep_} -- lemma: {word.lemma_}")
    print("------------------------------------------------------------------------------------------------------------------------------------------\n\n")

    subject_token = [w for w in word.children if w.dep_ in ["compound", "nsubj", "nsubjpass"]]
    subject = [w.text for w in word.children if w.dep_ in ["compound", "nsubj", "nsubjpass"]]
    auxillary_tokens = [x for x in word.children if x.dep_ in ["aux", "auxpass", "neg"]]
    root_token = [w for w in my_doc if w.dep_ == "ROOT"]
    auxillaries = [w.text for w in auxillary_tokens] 
    root = [x.text for x in root_token]
    

    print(f"<< Root: {root}\nAuxillaries: {auxillaries}\nSubject: {subject} >>")
    
    if not root:
        time.sleep(0.5)
        print(f"no root or subject found for word {word.text} -- skipping to next word")
        return          

    if word.children:
        time.sleep(0.5)
        for child in word.children:

            print(f"Word : {word.text} -- child : {child.i}:  {child} -- Dependency :  {child.dep_} -- Word Head :  {child.head}  lema: {word.lemma_}\n\n")

            if (child.dep_ == "prep") and child.children:
                time.sleep(0.5)
                print(f"the word {child.text} is a preposition and has children")
                det = None
                dirobj = [w for w in word.children if w.dep_ in ["dobj", "attr"]]
                relational, relational_modifiers, descriptions = find_relation(text_doc, child)
                
                if dirobj and dirobj[0].children:
                    det = " ".join([w.text for w in dirobj[0].children if w.dep_ == "det"])
                    object_modifiers = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["amod", "compound"] and not w.pos_ in ["PROPN"]])
                    possessive = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["poss"]])
                print(f"the possiseve should be set to 'my' -- {possessive}")
                context = get_context(child)
                expression = " ".join(x for x in [det if det else '', possessive if possessive else '', dirobj[0].text if dirobj else ''] if x)

            

                s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
                bond =  " ".join(x for x in [s.text for s in s_link] if x)
                    # bond = " ".join(x for x in [s_link[0].text if s_link else '', " ".join([w.text for w in s_link[0].children])]if x)
                # print(f"Clause objects: {dirobj[0].text if dirobj else 'None'}\nDeterminers:  {det if det else 'None'}\nCompliment:  {compliment if compliment else 'None'}")
                # if not subject:
                #     for z in word.children:
                #         if z.dep_ == "conj":
                #             for c in z.children:
                #                 if c.dep_ in ["poss", "nsubj", "nsubjpass"] and c.text.lower() in ["i", "you"]:
                #                     subject = [c.text]
                #                     subject_token = [c]
            elif child.dep_ == "mark" and child.children:
                time.sleep(0.5)
                print(f"the word {child.text} is a preposition and has children")
                det = None
                dirobj = [w for w in word.children if w.dep_ in ["dobj", "attr"]]
                relational, relational_modifiers, descriptions = find_relation(text_doc, child)
                
                if dirobj and dirobj[0].children:
                    det = " ".join([w.text for w in dirobj[0].children if w.dep_ == "det"])
                    object_modifiers = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["amod", "compound"] and not w.pos_ in ["PROPN"]])
                    possessive = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["poss"]])
                print(f"the possiseve should be set to 'my' -- {possessive}")
                context = get_context(child)
                expression = " ".join(x for x in [det if det else '', possessive if possessive else '', dirobj[0].text if dirobj else ''] if x)

            

                s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
                bond =  " ".join(x for x in [s.text for s in s_link] if x)
            elif child.dep_ ==  "ccomp" or child.dep_ == "relcl":
                time.sleep(0.5)
                print(f"the word {child.text} is a ccomp and has children")
                prep = [w for w in child.children if child.children and w.dep_ == "prep"]
                aux = smart_join([w for w in child.children if w.dep_ in ["aux", "auxpass", "neg"]])
                det = [w for w in child.children if w.dep_ == "det"]
                attributive = [w for w in child.children if w.dep_ == "attr"]
                comps = [w for w in child.children if w.dep_ in ["acomp"]]

                comp_subject, clause_obj, clarifications, descriptions = clarify(text_doc, child)
                if child.dep_ == "ccomp":
                    expression = " ".join(x for x in [comp_subject.text if comp_subject else '', aux if aux else '', child.text, comps[0].text if comps else '', clause_obj.text if clause_obj else ''] if x)
                if child.dep_ == "relcl":
                    expression = " ".join(x for x in [comp_subject.text if comp_subject else '', child.text, clause_obj.text if clause_obj else ''] if x)

                if prep:
                    relational, relational_modifiers, descriptions = find_relation(text_doc, child)

                details = " ".join([w.text for w in child.children if w.dep_ in ["amod", "compound"]])
                s_link = [w for w in child.children if child.children and w.dep_ == "cc"]
                bond =  " ".join(x for x in [s.text for s in s_link] if x)
                context = get_context(child)
                print(f"Clause objects: {clause_obj.text if clause_obj else 'None'}\nDeterminers:  {det[0].text if det else 'None'}\nAuxillaries:  {aux if aux else 'None'}\nCompliment:  {expression if expression else 'None'}")


            elif child.dep_ == "acomp":
                time.sleep(0.5)
                print(f" the word {child.text} is a acomp")
                expression = child.text
                print(f"Clause objects: {child.text if child else 'None'}\nCompliment:  {expression if expression else 'None'}")
                s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
                bond =  " ".join(x for x in [s.text for s in s_link] if x)
                context = get_context(child)
            
            elif child.dep == "npadvmod":
                conditional = " ".join([w.text for w in child.children if child.children and w.dep_ in ["amod", "advmod"]])
                det = " ".join([w.text for w in child.children if child.children and w.dep_ == "det"])
                nsubj = " ".join([w for w in child.children if child.children and w.dep in ["poss", "nsubj", "nsubjpass"]])
                context = get_context(child)
                
                expression = " ".join(x for x in [det if det else '', nsubj if nsubj else '',  conditional if conditional else '', child.text])

            elif child.dep_ == "dobj":
                abond = None
                det = " ".join([w.text for w in child.children if w.dep_ == "det"])
                prep = [w for w in child.children if child.children and w.dep_ == "prep"]
                aux = smart_join([w for w in child.children if w.dep_ in ["aux", "auxpass", "neg"]])
                sub = " ".join([w.text for w in child.children if child.children and w.dep_ in ["nsubj", "nsubjpass"]])

                if prep:
                    relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])
                context = get_context(child)

                expression = " ".join(x for x in [sub if sub else '', det if det else  '', aux if aux else '', child.text]if x)
                s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
                bond =  " ".join(x for x in [s.text for s in s_link] if x)
                details = "  ".join(w.text for w in child.children if child.children and w.dep_ in ["amod", "advmod"])

            elif child.dep_ in ["attr", "xcomp"]:
                time.sleep(0.5)
                expansion = None
                # new_link = [w for w in child.children if child.children and w.dep_ == "cc"]
                # link_family = " ".join(w.text for w in s_link[0].children)
                # # bond = " ".join([s_link[0].text, link_family]) if link_family else " ".join(s_link[0].text)

                # if s_link:
                #     bond =  " ".join([s_link[0].text, link_family]) if link_family else " ".join(s_link[0].text)
    
                details = " ".join(w.text for w in child.children if child.children and w.dep_ in ["amod", "advmod"])
                free_modifier = [w for w in child.children if child.children and w.dep_ == "xcomp"]
                comp_subject, clause_obj, clarifications, descriptions  = expand_argument(text_doc, child)
                if free_modifier:
                    expansion, extended_relation, modifiers, descriptions = expand_argument(text_doc, free_modifier[0])

                expression = " ".join([comp_subject if comp_subject else '', expansion if  expansion else ''])
                s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
                root_bond =  " ".join(x for x in [s.text for s in s_link] if x)
    # if not subject and word.children:
    #     for child in word.children:
    #         if child.dep_ == "conj" and child.children:
    #             subject = [w  for w in child.children if w.dep_ in [p"compound", "nsubj", "nsubjpass"]]

    # root_bond =  " ".join(x for x in [s.text for s in s_link] if x)
    print(f"subject_ling -- {subject_bond}")
    if word.children:
        print("yes ther's  children")
        s_link = [w for w in word.children if word.children and w.dep_ == "cc"]
        root_bond =  " ".join(x for x in [s.text for s in s_link] if x)
    print(f"subject link after {root_bond}")
    if subject:
        print("there is a subject")

    if subject and not subject_token:
        subject_toks = []
        for tok in text_doc:
            if tok.text in subject:
                subject_toks.append(tok)
                subject_token = subject_toks
    if not subject:
        print(f"still no subject found")
        continue
    
    if not subject_token:
        articles = ''
        subject_modifiers = ''
    else:
        articles = " ".join(x.text for x in [w for w in subject_token[0].children if subject_token and w.dep_ in ["det"]] if x)
        subject_modifiers = " ".join([w.text for w in subject_token[0].children if (subject_token[0].children and w.dep_ in ["advmod", "amod", "compound"])])
    verb_modifiers = " ".join([w.text for w in word.children if (word.children and w.dep_ in ["advmod", "amod", "compound"] and w.pos_ not in ["PROPN"])])

    # n_link = [w for w in subject_token[0].children if subject_token and w.dep_ == "cc"]
    # subject_bond = " ".join(x for x in [s.text for s in s_link] if x)
    time.sleep(0.5)
    joined_root = None
    root_expression = None
    root_conjunction = None
    print(f"checking root join process")
    print(f"root:  {word.text}")
    print(f"subject:  {subject[0]}")
    print(f"THE EXPRESSION BEFOE THE ROOT_EXPRESSION:  {expression}")
    if word.text in ["'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
        toks = f"{" ".join(subject) if subject else ''}" + " " + f"{word.text}"
        toks = toks.split()
        joined_root = smart_join(toks + auxillaries)
        root_conjunction = word.text
    print(f"joined root: {joined_root if joined_root else "no joined root"}\nsubject: {subject}\nauxillary tokens: {auxillaries}")
    parts = smart_join([joined_root] if joined_root else subject + auxillaries)
    if word.text not in ["am", "is", "are", "was", "were", "be", "been", "being", "'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
        root_expression = word.text
        expression = " ".join(x for x in [root_expression if joined_root else '', expression] if x)
    signal = " ".join(x for x in [possessive if possessive else '', articles if articles else '', parts if (subject and parts) else '', explative if explative else '', word.text if (not joined_root and not root_expression ) else root_expression if not joined_root else ''] if x)
    
    print(f"Final signal for root proposition:  {signal if signal else 'None'}")
    if signal and subject:
        print(f"setting dict with link:  {subject_bond}")
        observation = observations[f"ccomp_{word.i}"] = {
            "system" : "root",
            "signifier": signal if signal else None,
            "expression" : expression if expression else None,
            "subject_charge" : subject_modifiers if subject_modifiers else None,
            "object_charge" : object_modifiers if object_modifiers else None,
            "verb_charge" : verb_modifiers if verb_modifiers else None,
            "compliment_charge" : complement_modifiers if complement_modifiers else None,
            "comp_subject_charge" : comp_subject_modifiers if comp_subject_modifiers else None,
            "relational_signal" : relational_modifiers if relational_modifiers else None,
            "subject_bond" : subject_bond if subject_bond else None,
            "relation" : relational if relational else None,
            "relational_link" : extended_relation if extended_relation else None,
            "bond" : bond if bond else None,
            "clarifications" : clarifications if clarifications else None,
            "descriptions" : descriptions if descriptions else None,
            "details" : details if details else None,
            "context" : context if context else None,
            "modifiers" : modifiers if modifiers else None, 
            "root_bond" : root_bond if root_bond else None
            
        }

        final_root.append(observation)
## ==================================================================================
#                       YODEA FUNCTION ENTRY PINT
## ==================================================================================


def yield_dependency_associations(my_doc, all_findings:list, complete:list):
    """
    YODEA (Yield Orbital Dependency and Emoitnal Associatons) is an experimental nlp pipeline
    parsing semantic and structural components from text. YODEA uses semiotic concepts do provide
    key terms and phrases for both syngomatic and paradigmatic analaysis. 

    This function does not promise grammatically correct sentence sturctures or parts as it's primary role
    is for semeantic analysis. 

    Arguements:
    ----------
    all_findings : list -- a list of evey dictionary containing dependency events
    complete     : list -- a clean version of all_findings 
    """

    #-------------- Variables and data strucrues -----------

    text_doc = my_doc
    freq_modifier = None

    final_root = []
    final_ccomp = []
    final_conj = []
    final_rel = []
    final_adv = []
    


    def find_relation(doc, word):
        """Finds prepolstionas and related context. returns a preposltional strin"""
        article = None
        prep_subject = None
        describers = None
        complement = None
        print("find relations is being called")
        prep_object = [w for w in word.children if w.dep_ in ["pobj", "pcomp"]]
        print(f"the prep object is {prep_object[0] if prep_object else 'no prepositonal object found'}")
        relational_modifiers = " ".join([w.text for w in prep_object if w.children and w.dep_ in ["advmod", "amod", "compound"]])
        article = " ".join([d.text for d in word.children if word.children and d.dep_ == "det"])
        if prep_object and prep_object[0].children:
            prep_subject = " ".join([w.text for w in prep_object[0].children if w.dep_ in ["compound", "poss", "nsubj"]])
            describers = " ".join([w.text for w in prep_object[0].children if w.dep_ in ["amod", "advmod", "compound"]])
            complement = " ".join([w.text for w in prep_object[0].children if prep_object[0].children and w.dep_ == "dobj" ])

        relation = " ".join(x for x in [prep_subject if prep_subject else '',  article if article else '',  word.text, prep_object[0].text if prep_object else '', complement if complement else ''] if x)
        return relation, relational_modifiers, describers

    ## ===========================================================
    #                   HELPER FUNCTIONS
    ## =============================================================
    
    def smart_join(tokens):
        out = ""
        for tok in tokens:
            text = tok.text if hasattr(tok, "text") else tok
            is_clitic = text.startswith(("'", "’")) or text.lower() == "n't"
            if out and not is_clitic:
                out += " "
            out += text
        return out

    
    def expand_argument(doc:object, word:str) -> str:
        """Expands arguments with xcomp dependencies and prepositions"""
        extender = None
        relation = None
        modifiers = None
        descriptions = None
        prep = [w for w in word.children if word.children and w.dep_ == "prep"]
        aux = [w for w in word.children if word.children and w.dep_ in ["aux", "auxpass", "neg"]]
        explative = " ".join([w.text for w in word.children if (word.children and w.dep_ == "expl")])
        possessives = " ".join([w.text for w  in word.children if word.children and w.dep_ == "poss"])
        det = " ".join([w.text for w in word.children if (word.children and w.dep_ == "det")])
        descriptions = " ".join(w.text for w in word.children if word.children and w.dep_ in ["acomp", "advcomp"])
        
        if aux:
            for sign in aux[0].children:
                if sign.dep_ in ["aux", "auxpass"]:
                    extender = sign
            if prep:
                relation, modifiers, descriptions = find_relation(doc, word)
    
        expanded = " ".join(x for x in [extender.text if extender else '', " ".join(x for x in [w.text for w in aux] if x), explative if explative else '', det if det else '', possessives if possessives else '', word.text]if x) 
        return expanded, relation, modifiers, descriptions



    def clarify(doc, word):
        dirobj = None
        compliment_expression = None
        descriptions = None
        comp_subject = [w for w in word.children if w.dep_ == "nsubj"]
        dirobj = [w for w in word.children if word.children and  w.dep_ in ["pobj", "dobj"]]

        try:
            if comp_subject:
                comp_subject = comp_subject[0]
                compliment_expression = " ".join([w.text for w in comp_subject.children if w.dep_ in ["amod", "compound"]])
        except IndexError:
            print(f"The list for comp subject in {__name__} is out of range")
            comp_subject = None
            compliment_expression = None
        try:
            if dirobj:
                dirobj = dirobj[0]
                descriptions = " ".join([w.text for w in dirobj.children if w.dep_ in ["amod", "compound"]])
        except IndexError:
            print(f"The list for comp subject in {__name__} is out of range")
            descriptions = None
        return comp_subject, dirobj, compliment_expression, descriptions
    


    def qualify(qualifier, frequencies):
        if not qualifier:
            if frequencies:
                for child in freq_modifier[0].children:
                    for grandchild in child.children:
                        if grandchild.dep_ in ["advmod", "amod"]:
                            qualifier = [grandchild]
        return qualifier


    def get_context(word):
        context_modifiers = [w for w in word.children if word.children and w.dep_ in ["pobj"]]
        context = " ".join([w.text for w in context_modifiers if w.children and w.dep_ in ["advmod", "amod", "compound"]])
        return context


    print("==============================================================================")
    print(f"Enterine Yodea -- yield oribital dependency and emotinal associations")
    print("==============================================================================\n\n")



    def root_syngomatics(text_doc, word):

        articles = None
        subject = None
        subject_token = None
        expression = None
        det = None
        dirobj = None
        comp_subject = None
        possessive = None
        explative = None
        subject_modifiers = None
        verb_modifiers = None
        complement_modifiers = None
        object_modifiers = None
        comp_subject_modifiers = None
        verb_modifiers = None
        relational_modifiers = None
        subject_bond = None
        quantifier = None
        qualifier = None
        freq_modifier = None
        relational = None
        extended_relation = None
        details = None # stand in for complement modifiers
        descriptions = None # was object_modifiers
        clarifications = None # was comoplement modifiers
        modifiers = None
        context = None
        bond = None
        root_bond = None



        print(f"Analyzing root proposition for word - {word.text} -- dependency: {word.dep_} -- head: {word.head} -- head dep: {word.head.dep_} -- lemma: {word.lemma_}")
        print("------------------------------------------------------------------------------------------------------------------------------------------\n\n")

        subject_token = [w for w in word.children if w.dep_ in ["compound", "nsubj", "nsubjpass"]]
        subject = [w.text for w in word.children if w.dep_ in ["compound", "nsubj", "nsubjpass"]]
        auxillary_tokens = [x for x in word.children if x.dep_ in ["aux", "auxpass", "neg"]]
        root_token = [w for w in my_doc if w.dep_ == "ROOT"]
        auxillaries = [w.text for w in auxillary_tokens] 
        root = [x.text for x in root_token]
        

        print(f"<< Root: {root}\nAuxillaries: {auxillaries}\nSubject: {subject} >>")
        
        if not root:
            time.sleep(0.5)
            print(f"no root or subject found for word {word.text} -- skipping to next word")
            return          

        if word.children:
            time.sleep(0.5)
            for child in word.children:

                print(f"Word : {word.text} -- child : {child.i}:  {child} -- Dependency :  {child.dep_} -- Word Head :  {child.head}  lema: {word.lemma_}\n\n")

                if (child.dep_ == "prep") and child.children:
                    time.sleep(0.5)
                    print(f"the word {child.text} is a preposition and has children")
                    det = None
                    dirobj = [w for w in word.children if w.dep_ in ["dobj", "attr"]]
                    relational, relational_modifiers, descriptions = find_relation(text_doc, child)
                    
                    if dirobj and dirobj[0].children:
                        det = " ".join([w.text for w in dirobj[0].children if w.dep_ == "det"])
                        object_modifiers = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["amod", "compound"] and not w.pos_ in ["PROPN"]])
                        possessive = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["poss"]])
                    print(f"the possiseve should be set to 'my' -- {possessive}")
                    context = get_context(child)
                    expression = " ".join(x for x in [det if det else '', possessive if possessive else '', dirobj[0].text if dirobj else ''] if x)

                

                    s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
                    bond =  " ".join(x for x in [s.text for s in s_link] if x)
                        # bond = " ".join(x for x in [s_link[0].text if s_link else '', " ".join([w.text for w in s_link[0].children])]if x)
                    # print(f"Clause objects: {dirobj[0].text if dirobj else 'None'}\nDeterminers:  {det if det else 'None'}\nCompliment:  {compliment if compliment else 'None'}")
                    # if not subject:
                    #     for z in word.children:
                    #         if z.dep_ == "conj":
                    #             for c in z.children:
                    #                 if c.dep_ in ["poss", "nsubj", "nsubjpass"] and c.text.lower() in ["i", "you"]:
                    #                     subject = [c.text]
                    #                     subject_token = [c]
                elif child.dep_ == "mark" and child.children:
                    time.sleep(0.5)
                    print(f"the word {child.text} is a preposition and has children")
                    det = None
                    dirobj = [w for w in word.children if w.dep_ in ["dobj", "attr"]]
                    relational, relational_modifiers, descriptions = find_relation(text_doc, child)
                    
                    if dirobj and dirobj[0].children:
                        det = " ".join([w.text for w in dirobj[0].children if w.dep_ == "det"])
                        object_modifiers = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["amod", "compound"] and not w.pos_ in ["PROPN"]])
                        possessive = " ".join([w.text for w in dirobj[0].children if w.dep_ in ["poss"]])
                    print(f"the possiseve should be set to 'my' -- {possessive}")
                    context = get_context(child)
                    expression = " ".join(x for x in [det if det else '', possessive if possessive else '', dirobj[0].text if dirobj else ''] if x)

                

                    s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
                    bond =  " ".join(x for x in [s.text for s in s_link] if x)
                elif child.dep_ ==  "ccomp" or child.dep_ == "relcl":
                    time.sleep(0.5)
                    print(f"the word {child.text} is a ccomp and has children")
                    prep = [w for w in child.children if child.children and w.dep_ == "prep"]
                    aux = smart_join([w for w in child.children if w.dep_ in ["aux", "auxpass", "neg"]])
                    det = [w for w in child.children if w.dep_ == "det"]
                    attributive = [w for w in child.children if w.dep_ == "attr"]
                    comps = [w for w in child.children if w.dep_ in ["acomp"]]

                    comp_subject, clause_obj, clarifications, descriptions = clarify(text_doc, child)
                    if child.dep_ == "ccomp":
                        expression = " ".join(x for x in [comp_subject.text if comp_subject else '', aux if aux else '', child.text, comps[0].text if comps else '', clause_obj.text if clause_obj else ''] if x)
                    if child.dep_ == "relcl":
                        expression = " ".join(x for x in [comp_subject.text if comp_subject else '', child.text, clause_obj.text if clause_obj else ''] if x)

                    if prep:
                        relational, relational_modifiers, descriptions = find_relation(text_doc, child)

                    details = " ".join([w.text for w in child.children if w.dep_ in ["amod", "compound"]])
                    s_link = [w for w in child.children if child.children and w.dep_ == "cc"]
                    bond =  " ".join(x for x in [s.text for s in s_link] if x)
                    context = get_context(child)
                    print(f"Clause objects: {clause_obj.text if clause_obj else 'None'}\nDeterminers:  {det[0].text if det else 'None'}\nAuxillaries:  {aux if aux else 'None'}\nCompliment:  {expression if expression else 'None'}")


                elif child.dep_ == "acomp":
                    time.sleep(0.5)
                    print(f" the word {child.text} is a acomp")
                    expression = child.text
                    print(f"Clause objects: {child.text if child else 'None'}\nCompliment:  {expression if expression else 'None'}")
                    s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
                    bond =  " ".join(x for x in [s.text for s in s_link] if x)
                    context = get_context(child)
                
                elif child.dep == "npadvmod":
                    conditional = " ".join([w.text for w in child.children if child.children and w.dep_ in ["amod", "advmod"]])
                    det = " ".join([w.text for w in child.children if child.children and w.dep_ == "det"])
                    nsubj = " ".join([w for w in child.children if child.children and w.dep in ["poss", "nsubj", "nsubjpass"]])
                    context = get_context(child)
                    
                    expression = " ".join(x for x in [det if det else '', nsubj if nsubj else '',  conditional if conditional else '', child.text])

                elif child.dep_ == "dobj":
                    abond = None
                    det = " ".join([w.text for w in child.children if w.dep_ == "det"])
                    prep = [w for w in child.children if child.children and w.dep_ == "prep"]
                    aux = smart_join([w for w in child.children if w.dep_ in ["aux", "auxpass", "neg"]])
                    sub = " ".join([w.text for w in child.children if child.children and w.dep_ in ["nsubj", "nsubjpass"]])

                    if prep:
                        relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])
                    context = get_context(child)

                    expression = " ".join(x for x in [sub if sub else '', det if det else  '', aux if aux else '', child.text]if x)
                    s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
                    bond =  " ".join(x for x in [s.text for s in s_link] if x)
                    details = "  ".join(w.text for w in child.children if child.children and w.dep_ in ["amod", "advmod"])

                elif child.dep_ in ["attr", "xcomp"]:
                    time.sleep(0.5)
                    expansion = None
                    # new_link = [w for w in child.children if child.children and w.dep_ == "cc"]
                    # link_family = " ".join(w.text for w in s_link[0].children)
                    # # bond = " ".join([s_link[0].text, link_family]) if link_family else " ".join(s_link[0].text)

                    # if s_link:
                    #     bond =  " ".join([s_link[0].text, link_family]) if link_family else " ".join(s_link[0].text)
        
                    details = " ".join(w.text for w in child.children if child.children and w.dep_ in ["amod", "advmod"])
                    free_modifier = [w for w in child.children if child.children and w.dep_ == "xcomp"]
                    comp_subject, clause_obj, clarifications, descriptions  = expand_argument(text_doc, child)
                    if free_modifier:
                        expansion, extended_relation, modifiers, descriptions = expand_argument(text_doc, free_modifier[0])

                    expression = " ".join([comp_subject if comp_subject else '', expansion if  expansion else ''])
                    s_link = [w for w in child.children if child.children and w.dep_ == "cc"] 
                    root_bond =  " ".join(x for x in [s.text for s in s_link] if x)
        # if not subject and word.children:
        #     for child in word.children:
        #         if child.dep_ == "conj" and child.children:
        #             subject = [w  for w in child.children if w.dep_ in [p"compound", "nsubj", "nsubjpass"]]

        # root_bond =  " ".join(x for x in [s.text for s in s_link] if x)
        print(f"subject_ling -- {subject_bond}")
        if word.children:
            print("yes ther's  children")
            s_link = [w for w in word.children if word.children and w.dep_ == "cc"]
            root_bond =  " ".join(x for x in [s.text for s in s_link] if x)
        print(f"subject link after {root_bond}")
        if subject:
            print("there is a subject")

        if subject and not subject_token:
            subject_toks = []
            for tok in text_doc:
                if tok.text in subject:
                    subject_toks.append(tok)
                    subject_token = subject_toks
        if not subject:
            print(f"still no subject found")
            continue
        
        if not subject_token:
            articles = ''
            subject_modifiers = ''
        else:
            articles = " ".join(x.text for x in [w for w in subject_token[0].children if subject_token and w.dep_ in ["det"]] if x)
            subject_modifiers = " ".join([w.text for w in subject_token[0].children if (subject_token[0].children and w.dep_ in ["advmod", "amod", "compound"])])
        verb_modifiers = " ".join([w.text for w in word.children if (word.children and w.dep_ in ["advmod", "amod", "compound"] and w.pos_ not in ["PROPN"])])

        # n_link = [w for w in subject_token[0].children if subject_token and w.dep_ == "cc"]
        # subject_bond = " ".join(x for x in [s.text for s in s_link] if x)
        time.sleep(0.5)
        joined_root = None
        root_expression = None
        root_conjunction = None
        print(f"checking root join process")
        print(f"root:  {word.text}")
        print(f"subject:  {subject[0]}")
        print(f"THE EXPRESSION BEFOE THE ROOT_EXPRESSION:  {expression}")
        if word.text in ["'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
            toks = f"{" ".join(subject) if subject else ''}" + " " + f"{word.text}"
            toks = toks.split()
            joined_root = smart_join(toks + auxillaries)
            root_conjunction = word.text
        print(f"joined root: {joined_root if joined_root else "no joined root"}\nsubject: {subject}\nauxillary tokens: {auxillaries}")
        parts = smart_join([joined_root] if joined_root else subject + auxillaries)
        if word.text not in ["am", "is", "are", "was", "were", "be", "been", "being", "'s", "'ll", "'d", "n't", "v'e", "'d", "'re", "'m"]:
            root_expression = word.text
            expression = " ".join(x for x in [root_expression if joined_root else '', expression] if x)
        signal = " ".join(x for x in [possessive if possessive else '', articles if articles else '', parts if (subject and parts) else '', explative if explative else '', word.text if (not joined_root and not root_expression ) else root_expression if not joined_root else ''] if x)
        
        print(f"Final signal for root proposition:  {signal if signal else 'None'}")
        if signal and subject:
            print(f"setting dict with link:  {subject_bond}")
            observation = observations[f"ccomp_{word.i}"] = {
                "system" : "root",
                "signifier": signal if signal else None,
                "expression" : expression if expression else None,
                "subject_charge" : subject_modifiers if subject_modifiers else None,
                "object_charge" : object_modifiers if object_modifiers else None,
                "verb_charge" : verb_modifiers if verb_modifiers else None,
                "compliment_charge" : complement_modifiers if complement_modifiers else None,
                "comp_subject_charge" : comp_subject_modifiers if comp_subject_modifiers else None,
                "relational_signal" : relational_modifiers if relational_modifiers else None,
                "subject_bond" : subject_bond if subject_bond else None,
                "relation" : relational if relational else None,
                "relational_link" : extended_relation if extended_relation else None,
                "bond" : bond if bond else None,
                "clarifications" : clarifications if clarifications else None,
                "descriptions" : descriptions if descriptions else None,
                "details" : details if details else None,
                "context" : context if context else None,
                "modifiers" : modifiers if modifiers else None, 
                "root_bond" : root_bond if root_bond else None
                
            }

            final_root.append(observation)

    def component_syngomatics(text_doc, word):

            print()
            print(f"Analyzing clause comp proposition for word - {word.text} -- dependency: {word.dep_} -- head: {word.head} -- head dep: {word.head.dep_} -- lemma: {word.lemma_}")
            print("------------------------------------------------------------------------------------------------------------------------------------------\n\n")            

            articles = None
            subject = None
            subject_token = None
            expression = None
            det = None
            dirobj = None
            comp_subject = None
            possessive = None
            explative = None
            subject_modifiers = None
            verb_modifiers = None
            complement_modifiers = None
            object_modifiers = None
            comp_subject_modifiers = None
            verb_modifiers = None
            relational_modifiers = None
            subject_bond = None
            quantifier = None
            qualifier = None
            freq_modifier = None
            relational = None
            extended_relation = None
            details = None # stand in for complement modifiers
            descriptions = None # was object_modifiers
            clarifications = None # was comoplement modifiers
            context = None
            bond = None
            comp = None
            root_bond = None
            
            
            if word.head.dep_ == "ROOT":
                time.sleep(0.5)
                det = None
                modifier = None
                attributive = None
                dobj = None
                subject = None
    
       
                s_link = [w for w in word.head.children if word.head.children and w.dep_ == "cc"] 
                subject_bond =  " ".join(x for x in [s.text for s in s_link] if x)
                for child in word.head.children:
                    if child.dep_ in ["nsubj", "nsubjpass", "compound"]:
                        subject = [child]
                        s_link = [w for w in child.children if child.children and w.dep_ == "cc"]
                        subject_bond =  " ".join(x for x in [s.text for s in s_link])
                
                auxillaries = [w.text for w in word.children if w.dep_ in ["aux", "auxpass", "neg"]]
                attributive  = " ".join([w.text for w in word.children if (word.children and w.dep_ == "attr")])
                verb_modifiers = [w for w in word.children if w.dep_ in ["advmod", "amod"]]
                dobj = [w for w in word.children if (word.children and w.dep_ == "dobj")]
                subj_articles = " ".join(w.text for w in word.children if (word.children and w.dep_ == "det"))

                if dobj:
                    det = " ".join([w.text for w in dobj[0].children if (dobj[0].children and w.dep_ == "det")])
                if dobj and dobj[0].children:
                    print(f"dobj found in the wrod {dobj[0].text}")    
                    descriptions = [w.text for w in dobj[0].children if (dobj[0].children and w.dep_ in ["compound", "advmod", "amod"] and w.pos_ not in "PROPN")]
                    expression = " ".join(x for x in [det if det else '', modifier if modifier else '', dobj[0].text if dobj else '', attributive if attributive else ''] if x)
                    print(f" complliment found for dobj:  {expression}")

                
                
                freq_modifier = None
                if verb_modifiers:
                    freq_modifier = [w for w in verb_modifiers[0].children if (verb_modifiers and verb_modifiers[0].children and w.dep_ in ["npadvmod"])]
                    qualifier = [w for w in freq_modifier if (freq_modifier and freq_modifier[0].children and w.dep_ in ["npadvmod", "nummod"])]
                if not freq_modifier:
                    qualifier = qualify(qualifier, freq_modifier)
                if verb_modifiers and freq_modifier:
                    verb_modifiers = " ".join(x for x in [freq_modifier[0].text if freq_modifier else '', verb_modifiers[0].text if verb_modifiers else ''])
                else:
                    verb_modifiers = verb_modifiers[0].text if verb_modifiers else ''

                print(f"first compliment found : {expression if expression else 'None'}")
                print(f"Clause objects: {dobj[0].text if dobj else 'None'}\nDeterminers:  {det if det else 'None'}\nAuxillaries:  {auxillaries if auxillaries else 'None'}\nCompliment:  {expression if expression else 'None'}")


            ## checks to see if the current word has a differnt subject
            if word.children:
                time.sleep(0.5)
                subjectextraction = [w for w in word.children if w.dep_ in ["nsubj", "nsubjpass"]]
                if subjectextraction:
                    subject_modifiers = " ".join([w.text for w in subjectextraction[0].children if (subjectextraction[0].children and w.dep_ in ["compound", "amod", "advmod"])])
                    subject = subjectextraction

                prep = [w for w in word.children if w.dep_ in ["prep", "mark"]]
                det = " ".join([w.text for w in word.children if w.dep_ == "det"])
                dobj = [w for w in word.children if w.dep_ == "dobj"]
                attributive = " ".join([w.text for w in word.children if w.dep_ == "attr"])
                expression = " ".join(x for x in [det if det else '', dobj[0].text if dobj else '', attributive if attributive else ''] if x)
                print(f"ccomp subject: {subject if subject else 'None'}\nCompliment:  {expression if expression else 'None'}\nAttributive:  {attributive if attributive else 'None'}")
                
                if prep:
                    relational = find_relation(text_doc, word)
                time.sleep(0.5)


                if not expression:
                    time.sleep(0.5)
                    print(f"no compliment found for the word {word.text}. Checking for ccomp or dobj children")
                    check = [w for w in word.children if w.dep_ == "ccomp"]
                    do = [w for w in word.children if w.dep_ == "dobj"]
                    acomp = [w for w in word.children if w.dep_ == "acomp"]
                    mark = [w for w in word.children if w.dep_ == "mark"]
                    if any(child.dep_ in ["prep"] for child in word.children):
                        print(f"you have found a preposiotn in the verb clause { child.text}")
                        time.sleep(0.5)
                        det = None
                        prep = [w for w in word.children if w.dep_ in ['prep']]
                        if prep:
                            relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])

                        print(f"the word {child.text} is a preposition and has children")
                        
                        dirobj = [w for w in prep[0].children if prep and prep[0].children and w.dep_ in ["pobj", "dobj", "attr"]]
                        det = " ".join(x for x in [w.text for w in dirobj[0].children if dirobj and dirobj[0].children and w.dep_ == "det"] if x)
                        expression = " ".join(x for x in [prep[0].text if prep else '', det if det else '', dirobj[0].text if dirobj else ''] if x)                  
                        print(f"ccomp preposlitoin compliemnt : {expression}")
                        s_link = [w for w in prep[0].children if prep and prep[0].children and w.dep_ == "cc"] 
                        bond =  " ".join(x for x in [s.text for s in s_link] if x)
                        
                        
                        # qualifier = [w for w in freq_modifier if (freq_modifier and freq_modifier.children and freq_modifier[0].text in ["npadvmod", "nummod"]) or w.child for w in freq_modifier.children.child if (freq_modifier and freq_modifier.children and freq_modifier.children.child and w.child.dep_ in ["advmod", "amod"])]
                        break

                    elif check:
                        print(f"ccomp found for the word {word.text} -- extracting the clause compliment")
                        token = check[0]
                        aux = None
                        request = None
                        aux = smart_join([w.text for w in token.children if (token.children and w.dep_ in ["aux", "neg"]) ])      
                        comp = next(x for x in check if (x.dep_ == "ccomp" and x.head.text == word.text))
                        prep = [w for w in word.children if w.dep_ == "prep"]

                        if not comp:
                            pass

                        if comp.head.dep_ == "conj" and comp.text != comp.head.text:
                            request = comp.head.text
                        if prep:
                            relational, relational_modifiers, descriptions = find_relation(text_doc, prep[0])
   
                        s_link = [w for w in token.children if w.dep_ == "cc"]
                        bond =  " ".join(x for x in [s.text for s in s_link] if x)
                        comp_subject, clause_obj, clarifications, descriptions = clarify(text_doc, token)
                        context = get_context(token)
                        details = " ".join([w.text for w in comp.children if w.dep_ in ["compound", "amod", "advmod"]])    
                        expression = " ".join(x for x in [request if request else '', clause_obj.text if dobj else '', comp_subject.text if comp_subject else '', aux if aux else '', comp.text if comp else ''] if x)
                        print(f"Clause objects: {clause_obj if clause_obj else 'None'}\nAuxillaries:  {aux if aux else 'None'}\nCompliment:  {expression if expression else 'None'}")
                    
                    elif do:
                        time.sleep(0.5)
                        print(f"dobj found for the word {word.text} -- extracting the clause compliment")
                        name = do[0]
                        det = None
                        s_link = [w for w in name.children if w.dep_ == "cc"]
                        bond =  " ".join(x for x in [s.text for s in s_link] if x)
                        context = get_context(name)
                        if name.children:
                            det = [n for n in name.children if n.dep_ == "det"]
                            object_modifiers = " ".join([w.text for w in name.children if w.dep_ in ["compound", "amod", "advmod"]])
                        expression = " ".join(x.text for x in [det[0] if det else '', name] if x)
                        print(f"Clause objects: {name.text if name else 'None'}\nDeterminers:  {det[0].text if det else 'None'}\nCompliment:  {expression if expression else 'None'}")

                    elif acomp:
                        time.sleep(0.5)
                        print(f" the word {child.text} is a acomp")
                        expression = " ".join([w.text for w in acomp])
                        print(f"Clause objects: {child.text if child else 'None'}\nCompliment:  {expression if expression else 'None'}")




            clause = None
            clause_mod = None
            clause_noun = None
            if word.head.dep_ in  ["advcl", "relcl"] and word.head.children:
                print("fount the avbl")
                if word.head.children:
                    print(f'children found for the word {word.head.text}')
                    for child in word.head.children:
                        if child.dep_ == 'mark':
                            clause = child.text
                        if child.dep_ == 'nsubj':
                            clause_noun = child.text
                clause_mod = word.head.text


            if not subject:
                print(f"no subject found for word {word.text} -- skipping to next word")
                time.sleep(0.5)

            
            print(f'clause : {clause} -- subject clause :  {clause_noun} -- clause modifier : {clause_mod}')
            conditional_charge = " ".join(x for x in [clause if clause else "", clause_noun if clause_noun else "", clause_mod if clause_mod else ""])
            
            subject_modifiers = [w.text for w in word.children if w.dep_ in ["compound", "amod", "advmod"] and w.pos_ not in ["PROPN"]]
            subj_articles = " ".join([w.text for w in word.children if w.dep_ == "det"])
            joined_root = None
            str_sub = " ".join([w.text for w in subject]) if subject else ''
            if subject:
                aux = smart_join(subject + auxillaries) if len(auxillaries) > 1 else "".join(auxillaries)
            else:
                aux = None

            ccomp_signal = " ".join(x for x in [subj_articles if subj_articles else '', joined_root if joined_root else str_sub if str_sub else '', aux if (aux and subject) else '', word.text if (subject and not joined_root) else ''] if x)
            print(f"Final signal for ccomp proposition:  {new_signal if new_signal else 'None'}")
            if new_signal and subject:

                observation = observations[f"ccomp_{word.i}"] = {
                                    "system" : "ccomp",
                                    "signifier": signal if ccomp_signal else None,
                                    "expression" : expression if expression else None,
                                    "subject_charge" : subject_modifiers if subject_modifiers else None,
                                    "object_charge" : object_modifiers if object_modifiers else None,
                                    "verb_charge" : verb_modifiers if verb_modifiers else None,
                                    "compliment_charge" : complement_modifiers if complement_modifiers else None,
                                    "comp_subject_charge" : comp_subject_modifiers if comp_subject_modifiers else None,
                                    "conditional" : conditional_charge  if conditional_charge else None,
                                    "relational_signal" : relational_modifiers if relational_modifiers else None,
                                    "subject_bond" : subject_bond if subject_bond else None,
                                    "relation" : relational if relational else None,
                                    "relational_link" : extended_relation if extended_relation else None,
                                    "bond" : bond if bond else None,
                                    "clarifications" : clarifications if clarifications else None,
                                    "descriptons" : descriptions if descriptions else None,
                                    "details" : details if details else None,
                                    "context" : context if context else None,
                                    "modifiers" : modifiers if modifiers else None, 
                                    "root_bond" :  root_bond if root_bond else None

                                }
                final_ccomp.append(observation)


    for word in my_doc:
            observations = {}
            semantic_role = None

            time.sleep(0.5)
            if word.dep_ == "ROOT" and word.text.loower():
                root_syngomatics(text_doc, word)

            
