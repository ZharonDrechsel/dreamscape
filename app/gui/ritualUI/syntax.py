# -*- coding: utf-8 -*-
"""
Created on Sun Nov 16 22:41:47 2025

@author: zdrec
"""


import spacy # type: ignore
import nltk
import re
import time
# import depbug_messages as process
from typing import List, Dict, Tuple, Optional
class Syntax:
   
    _nlp = None  # Class variable to cache spaCy model
    
    @classmethod
    def get_nlp(cls):
        """Load spaCy model once and cache it"""
        if cls._nlp is None:
            cls._nlp = spacy.load("en_core_web_lg")
        return cls._nlp
    
    def __init__(self, sentence:str, parts_of_speech:dict, semantic_package:dict,  strict_pos = False):
        self.sentence = sentence
        self.transformation = None
        self.pattern = None
        self.strict_pos = strict_pos
        
        self.parts = []

        if parts_of_speech:
            self.conjunctions = parts_of_speech['conjunctions']
            self.prepositions = parts_of_speech['prepositions']
            self.auxilaries = parts_of_speech['auxillaries']
            self.pronouns = parts_of_speech['pronouns']
            self.subordinates = parts_of_speech["subordinates"]
            self.relative_pronouns = parts_of_speech["relatives"]
            self.formalities = parts_of_speech["formalities"]
    
        if semantic_package:
            self.WH_STARTERS = semantic_package['wh_starters']
            self.REQ_STARTERS = semantic_package['req_starters']
            self.COMMAND_VERBS = semantic_package['command_verbs']

        self.pron = ["i", "we", 'they', 'them', 'us', 'me', 'my', 'out']
        self.quantifiers  = ["a", "an", "that", "those", "these", "all", "any", "each", "both", "enough", "either", "every", "few", "fewest", "fewer", "both", "many", "half", "lots", "many", "more", "none"]


        self._nlp = self.get_nlp()

    def analyze_syntax(self, sentence: str) -> str:
        """
        Analyzes sentence structure and returns sentence type.
        Returns: 'interrogative', 'imperative', 'exclamative', or None (for declarative)
        """

        print()
        print(f"Source -- {self} : method -- analyze syntax")

    
        if not isinstance(sentence, str) or not sentence.strip():
            return None
    
        s = sentence.strip()
        if not self._nlp:
            print("no nlp docs...")
        doc = self._nlp(s)
        
 
        first = doc[0].lemma_.lower() # first word base form
        second = doc[1].lemma_.lower() if len(doc) > 1 else None# second word base form
        
        print("printing doc for sentence.......")
        print(doc)
        print("printing sentiements.....")
        print(f"First token: {doc[0].text}, POS: {doc[0].pos_}, TAG: {doc[0].tag_}")
        print(doc.text)
        for i, token in enumerate(doc):
            print(f"{i}: {token.text}, POS: {token.pos_}, TAG: {token.tag_}")
        print(doc.sentiment)

        if not self.strict_pos:
            if doc[0].pos_ == "VERB" and doc[0].tag_ == "VB":
                return 'imperative'
        else:
            if (self.COMMAND_VERBS and first in self.COMMAND_VERBS) or (doc[0].pos_ == "VERB" and doc[0].tag_ == "VB"):
                return 'imperative'


        # if first in self.COMMAND_VERBS: # specific for accounting
        #     print(F"command verg {first} identified - returning 'imperative")
        #     return 'imperative'
        
        
        if first == "what" and len(doc) > 1 and doc[1].lower_ in {"a","an"}:
            print(f"identified word '{first}' follwoed by 'am'.\nreturning exlamitive!!!")
            return 'exclamative'
        if first == "how" and len(doc) > 1:
            print(f"identified word '{first}'")
            second_token = doc[1]
            if second_token.pos_ == "ADJ":
                print(f" the word '{first}' is followed by an ADJ.\nReturning exlamative!!!")
                return 'exclamative'
            
        # if first == 'please' and len(doc) > 1 and second in self.COMMAND_VERBS:
        #     print(f" first word 'please' : returning request")
        #     return 'polite_request'
        second_pos = doc[1].pos_ if len(doc) > 1 else None
        # if first == 'please' and len(doc) > 1 and second_pos.lower() == 'verb':
        #     return 'polite_request'

        if first == 'please' and len(doc) > 1:
            if self.strict_pos:
                if second_pos == 'VERB':
                    return 'polite_request'
            else:
                if (self.COMMAND_VERBS and second in self.COMMAND_VERBS) or second_pos == 'VERB':
                    return 'polite_request'
        # Imperative check: starts with base verb (VB tag)
        if doc[0].pos_ == "VERB" and doc[0].tag_ == "VB" and doc[0].text.lower() != "let":
            return 'imperative'
        
        # Wh-opener → interrogative
        if first in self.WH_STARTERS:
            print("first word in WH Starters, reterning interoggative")
            return 'interrogative'
        

        
        # Aux/modal opener → interrogative
        if first in self.REQ_STARTERS:
            return 'interrogative'
        

        # Subject–aux inversion
        aux_tokens = [t for t in doc if t.dep_ == "aux" or t.tag_ == "MD"]
        subj_tokens = [t for t in doc if t.dep_ in ("nsubj","nsubjpass")]
        if aux_tokens and subj_tokens and aux_tokens[0].i < subj_tokens[0].i:
            return 'interrogative'
        
        # Fallback: ends with "?"
        if s.endswith("?"):
            return 'interrogative'

        return None  # Declarative (no special structure detected)

    def get_parts(self, phrase, extension = None):
        my_tokes = []
        start = 0
        word_one = None
        for index, char in enumerate(phrase):

            if char in [',', ';', '-']:
                pending = phrase[start:index]
                if pending.strip():
                    my_tokes.append(pending)
                my_tokes.append(char)
                start = index + 1

            elif char == ' ':
                word = phrase[start:index]
                if extension and word.strip():
                    if word_one:
                        if f"{word_one} {word}" in extension:
                            my_tokes.append(f"{word_one} {word}")
                        if word.strip():
                            my_tokes.append(word)
                    if word.strip():
                        my_tokes.append(word)
                if word.strip():
                    my_tokes.append(word)
                word_one = word
                start = index + 1

        if start < len(phrase):
            tail = phrase[start:]
            if tail.strip():
                my_tokes.append(tail)
        return my_tokes
        

    def get_morphology(self, sentence: str):
        pos_map = {}
        phrase_doc = self._nlp(sentence)
        
        for word in phrase_doc:
            tag = word.pos_ 
            if word not in pos_map:
                pos_map[word] = tag
                
    def get_dependencies(self, parts):
        dep_map = {}
        sentence = " ".join(parts)
        phrase_doc = self._nlp(sentence)

        for word in phrase_doc:
            dep = word.dep_
            if word not in dep_map:
                dep_map[word] = dep
        return dep_map


    def _tokenize(self,sentence):

        my_tokes = []
        start = 0

        for index, char in enumerate(sentence):
            if char in [',', ';', '-']:
                word = 'char'
                my_tokes.append(char)
                start = index + 1
            elif char == ' ':
                word = sentence[start:index]
                if word.strip():
                    my_tokes.append(word)
                start = index + 1

        if start < len(sentence):
            my_tokes.append(sentence[start:].strip())
        return my_tokes


    
    # def get_complex_structure(self, sentence):
    #     """
    #     Extracts embedded question/request from complex sentences.
    #     E.g., "If I leave, who will be in charge" → "who will be in charge"
    #     """
    #     print()
    #     print(f"")
    #     print(f"getting complext structure parts for:\n{sentence}")


    #     # parts = []
    #     my_tokes = self.get_parts(sentence)

    #     # my_tokes = self._tokenize(sentence)

    #     print(f"parts to analyze:  {my_tokes}")

    #     pattern = r'^\s*\S.*\S?\s*,\s*\S.*\S?\s*$'
    #     comma_check = bool(re.match(pattern, sentence))

    #     clause_role = "independent"
    #     if comma_check:
    #         print(f"found pattern match for a comma based prep.")
    #         print(my_tokes[0].lower())

    #         if my_tokes[0].lower() in self.conjunctions \
    #                                 or my_tokes[0].lower() in self.prepositions \
    #                                 or my_tokes[0].lower() in self.auxilaries \
    #                                 or my_tokes[0].lower() in self.subordinates \
    #                                 or my_tokes[0].lower().endswith("ing") \
    #                                 or my_tokes[0].lower().endswith("ly"):
    #             print()
    #             print(f"found conjunction or prepostional word -- {my_tokes[0]}")

    #             # Check for comma-separated structure
    #             print(f"the word {my_tokes[0]} was found in one of the lists.")
    #             print(f" the tokens match the pattern {pattern}")
    #             if my_tokes[0].lower() == 'if':
    #                 clause_role = "dependent"
    #             return self._structured_parts(sentence, clause = clause_role)                        
    #         else:
    #             doc = self._nlp(sentence)
    #             for idx, term in enumerate(my_tokes):
    #                 t = term.lower()

    #                 if t in self.prepositions or t in self.conjunctions or t in self.auxilaries:
    #                     # look ahead safely
    #                     if idx + 1 < len(my_tokes):
    #                         nxt = my_tokes[idx + 1].lower()

    #                         if nxt in ["i", "we", "you", "they", "those", "these", "that", "this"] \
    #                         or nxt in self.WH_STARTERS \
    #                         or nxt == "of"\
    #                         or doc[1].dep_ == "neg":

    #                             left, right = sentence.split(",", 1)

    #                             left = left.rstrip()          # remove trailing space
    #                             right = ", " + right.lstrip() # attach comma cleanly to right clause

    #                             restructured = ''.join([left, right])
    #                             return self._structured_parts(restructured)
    #                             # return parts[0] if self.strict_pos else parts


    #     else:
    #         # No comma - search for wh-word or modal within sentence
    #         print("checking complex pattterns")
    #         matches = r'|'.join(re.escape(word) for word in self.conjunctions + self.prepositions + self.auxilaries + self.pronouns + self.subordinates)
    #         pattern = rf"\b({matches})\b"

    #         print(pattern)
    #         findings = list(re.finditer(pattern, sentence))

    #         if findings:
    #             a = None
    #             b = None
    #             for match in findings:
    #                 a = match.group()
    #                 b = match.start()
    #                 print(a, b)
    #             # Find first wh-word or modal and return from there
    #             print(f"found a match for the pattern {pattern} at index {b if b else ''} ")
    #             print("prepositinoal match")
    #             print(match)
    #             wh_index = None
    #             modal_index = None
    #             print(f"wh index: {wh_index}, modal index: {modal_index}")
    #             for i, tok in enumerate(my_tokes):
    #                 if tok.lower() in self.WH_STARTERS and wh_index is None:
    #                     print(f"found a wh-word at index {i}")
    #                     print(f"the word {tok} was found in the list of wh starters")
    #                     wh_index = i
    #                 elif tok.lower() in self.REQ_STARTERS and modal_index is None:
    #                     print(f"found a modal at index {i}")
    #                     print(f"the word {tok} was found in the list of request starters")
    #                     modal_index = i
    #             print()
    #             # Prefer wh-word over modal
    #             if modal_index is not None and my_tokes[modal_index] in self.auxilaries:
    #                 print("the current projection of a modal index and conjunctions is true")
    #                 return " ".join(my_tokes)
    #             if modal_index is not None and my_tokes[modal_index - 1].lower() in ['i', 'we', 'they', 'he', 'she', "i'm", "i've", "we've", "he's", "she's", "they've"]:
    #                 start = max(0, modal_index - 1)
    #                 return " ".join(my_tokes[start:]) if self.strict_pos else [" ".join(my_tokes[0:start]), " ".join(my_tokes[start:])]
    #             if wh_index is not None and my_tokes[wh_index -1] not in self.conjunctions:
    #                 return " ".join(my_tokes[wh_index:]) if self.strict_pos else [" ".join(my_tokes[0:wh_index]), " ".join(my_tokes[wh_index:])]
    #             elif modal_index is not None:
    #                 return " ".join(my_tokes[modal_index:]) if self.strict_pos else [" ".join(my_tokes[:modal_index]), " ".join(my_tokes[modal_index:])]
    #             elif modal_index is None and wh_index is None:
    #                 print("both indexes are none")
    #                 doc = self._nlp(sentence)
    #                 for i, word in enumerate(doc):
    #                     if str(word.dep_) in ["pobj", "advicl"] and (str(doc[i +1].dep_) in ["nsubj", "nsubjpass"] and str(doc[i + 2].dep_) in ["ROOT"]):
    #                         print(f"found word as a pobj:  {word.text}")
    #                         check = word.i #max(0, i)
    #                         print(f"word found at index {check}")
    #                         print(my_tokes[check])
    #                         return " ".join(my_tokes[check:]) if self.strict_pos else [" ".join(my_tokes[:check]), " ".join(my_tokes[check:])]
    #                     elif str(word.dep_) in ["pobj", "advcl"] and str(doc[i +1].dep_) in ["nsubj", "nsubjpass"]:
    #                         print(f"found word as a pobj:  {word.text}")
    #                         check = word.i #max(0, i)
    #                         print(f"word found at index {check}")
    #                         print(my_tokes[check])
    #                         return " ".join(my_tokes[check:]) if self.strict_pos else [" ".join(my_tokes[:check +1]), " ".join(my_tokes[check +1:])]
                
    #     return  " ".join(my_tokes)



    def get_complex_structure(self, sentence):
            """
            Extracts embedded question/request from complex sentences.
            E.g., "If I leave, who will be in charge" → "who will be in charge"
            """
            print()
            print(f"")
            print(f"getting complext structure parts for:\n{sentence}")


            # parts = []
            my_tokes = self.get_parts(sentence)
            incdices = []
            no_comma_indices = []
            # my_tokes = self._tokenize(sentence)

            print(f"parts to analyze:  {my_tokes}")

            pattern = r'^\s*\S.*\S?\s*,\s*\S.*\S?\s*$'
            comma_check = bool(re.match(pattern, sentence))

            clause_role = "independent"
            if comma_check:
                print(f"found pattern match for a comma based prep.")
                print(my_tokes[0].lower())

                if my_tokes[0].lower() in self.conjunctions \
                                        or my_tokes[0].lower() in self.prepositions \
                                        or my_tokes[0].lower() in self.auxilaries \
                                        or my_tokes[0].lower() in self.subordinates \
                                        or my_tokes[0].lower().endswith("ing") \
                                        or my_tokes[0].lower().endswith("ly"):
                    print()
                    print(f"found conjunction or prepostional word -- {my_tokes[0]}")

                    # Check for comma-separated structure
                    print(f"the word {my_tokes[0]} was found in one of the lists.")
                    print(f" the tokens match the pattern {pattern}")
                    if my_tokes[0].lower() == 'if':
                        clause_role = "dependent"
                    return self._structured_parts(sentence, clause = clause_role)                        
                else:
                    doc = self._nlp(sentence)
                    for idx, term in enumerate(my_tokes):
                        t = term.lower()

                        if t in self.prepositions or t in self.conjunctions or t in self.auxilaries:
                            # look ahead safely
                            if idx + 1 < len(my_tokes):
                                nxt = my_tokes[idx + 1].lower()

                                if nxt in ["i", "we", "you", "they", "those", "these", "that", "this"] \
                                or nxt in self.WH_STARTERS \
                                or nxt == "of"\
                                or doc[1].dep_ == "neg":

                                    left, right = sentence.split(",", 1)

                                    left = left.rstrip()          # remove trailing space
                                    right = ", " + right.lstrip() # attach comma cleanly to right clause

                                    restructured = ''.join([left, right])
                                    return self._structured_parts(restructured)
                                    # return parts[0] if self.strict_pos else parts


            else:
                # No comma - search for wh-word or modal within sentence
                print("checking complex pattterns")
                matches = r'|'.join(re.escape(word) for word in self.conjunctions + self.prepositions + self.auxilaries + self.pronouns + self.subordinates)
                pattern = rf"\b({matches})\b"

                print(f"cmoplext structure no commma matches -- {matches}")

                print(pattern)
                findings = list(re.finditer(pattern, sentence))

                if findings:
                    a = None
                    b = None
                    for match in findings:
                        a = match.group()
                        b = match.start()
                        print(a, b)
                    # Find first wh-word or modal and return from there
                    print(f"found a match for the pattern {pattern} at index {b if b else ''} ")
                    print("prepositinoal match")
                    print(match)
                    wh_index = None
                    modal_index = None
                    print(f"wh index: {wh_index}, modal index: {modal_index}")
                    for i, tok in enumerate(my_tokes):
                        if tok.lower() in self.WH_STARTERS and wh_index is None:
                            print(f"found a wh-word at index {i}")
                            print(f"the word {tok} was found in the list of wh starters")
                            wh_index = i
                        elif tok.lower() in self.REQ_STARTERS and modal_index is None:
                            print(f"found a modal at index {i}")
                            print(f"the word {tok} was found in the list of request starters")
                            modal_index = i
                    print()
                    # Prefer wh-word over modal
                    if modal_index is not None and my_tokes[modal_index] in self.auxilaries:
                        print("the current projection of a modal index and conjunctions is true")
                        return " ".join(my_tokes)
                    if modal_index is not None and my_tokes[modal_index - 1].lower() in ['i', 'we', 'they', 'he', 'she', "i'm", "i've", "we've", "he's", "she's", "they've"]:
                        start = max(0, modal_index - 1)
                        return " ".join(my_tokes[start:]) if self.strict_pos else [" ".join(my_tokes[0:start]), " ".join(my_tokes[start:])]
                    if wh_index is not None and my_tokes[wh_index -1] not in self.conjunctions:
                        return " ".join(my_tokes[wh_index:]) if self.strict_pos else [" ".join(my_tokes[0:wh_index]), " ".join(my_tokes[wh_index:])]
                    elif modal_index is not None:
                        return " ".join(my_tokes[modal_index:]) if self.strict_pos else [" ".join(my_tokes[:modal_index]), " ".join(my_tokes[modal_index:])]
                    elif modal_index is None and wh_index is None:
                        print("both indexes are none")
                        doc = self._nlp(sentence)
                        for i, word in enumerate(doc):
                            if i < len(doc) - 2:  # Ensure we don't go out of bounds
                                if str(word.dep_) in ["pobj", "advicl", "mark"] and (str(doc[i +1].dep_) in ["nsubj", "nsubjpass"] and str(doc[i + 2].dep_) in ["ROOT"]):
                                    print(f"found word as a pobj:  {word.text}")
                                    check = word.i #max(0, i)
                                    print(f"word found at index {check}")
                                    print(my_tokes[check])
                                    return " ".join(my_tokes[check:]) if self.strict_pos else [" ".join(my_tokes[:check]), " ".join(my_tokes[check:])]
                                elif str(word.dep_) in ["pobj", "advcl", "mark"] and str(doc[i +1].dep_) in ["nsubj", "nsubjpass"]:
                                    print(f"found word as a pobj:  {word.text}")
                                    check = word.i #max(0, i)
                                    print(f"word found at index {check}")
                                    print(my_tokes[check])
                                    return " ".join(my_tokes[check:]) if self.strict_pos else [" ".join(my_tokes[:check +1]), " ".join(my_tokes[check +1:])]
                        
            return  " ".join(my_tokes)


    def _seperate_clauses(self, text:str):

        print(f"+ received text for analysis:\n----------------------------\n{text}")
        print("\n")
        time.sleep(1)
        

        parts = []
        punct_indices = []
        no_punct_indices = []
        doc = self._nlp(text)
        seen_root_idx = 0

        
        time.sleep(1)
        punct_indices = self._evaluate_punct_pattern(text, punct_indices, doc)

        print()
        print("Evaluating for clauses with missing puncturation.")
        print()

        print()
        time.sleep(1)

        headers = ["Current Word", "Current Dep", "Cur Head", "Prev Word", "Prev Dep", "Prev Head", "Match", "Dependency Check"]
        spacing = max(
            max(len(token.text) for token in doc),
            max(len(h) for h in headers)
        ) + 3

        print("".join(h.ljust(spacing) for h in headers))
        print("---------------------------------------------------------------------------------------")
        for i, word in enumerate(doc):

            current_word = word.text
            previous_token = doc[i - 1]
            prev = doc[i - 1].text if i > 0 else None

            if word.dep_ == "ROOT":
                seen_root_idx = word.idx

            no_punct_indices = self._get_pronoun_clause(word, previous_token, no_punct_indices, i, doc, spacing, seen_root_idx)
            if str(word.dep_) == "nsubj":
                if word.i == 0:
                    continue
                no_punct_indices = self._get_subject_clauses(word, previous_token, no_punct_indices, i, seen_root_idx, doc, spacing)

            no_punct_indices = self.get_determiner_clause(word, previous_token, no_punct_indices, i, doc, spacing)
            no_punct_indices = self.get_conjunction_clauses(word, previous_token, no_punct_indices, i, doc, spacing)
            no_punct_indices = self.get_mark_clause(word, previous_token, no_punct_indices, i, doc, spacing)
            no_punct_indices = self.get_object_clause(word, previous_token, no_punct_indices, i, doc, spacing)
            no_punct_indices = self._get_compound_clause(word, previous_token, no_punct_indices, i, doc, spacing)
            no_punct_indices = self._get_dependent_clause(word, previous_token, no_punct_indices, i, doc, spacing)
            
        if 0 in punct_indices:
            punct_indices.remove(0)
        if 0 in no_punct_indices:
            no_punct_indices.remove(0)
        all_indices = sorted(set(punct_indices + no_punct_indices))
        print(f"All indices found:  {all_indices}")
        final_parts = []
        start = 0
        for idx in all_indices:
            print(f"Text part at index {idx}:   {text[start:idx].strip()}")
            final_parts.append(text[start:idx].strip())
            start = idx
        final_parts.append(text[start:].strip())

        print(f"final seperation:   {final_parts}")


        return final_parts



        
    def _evaluate_punct_pattern(self, text:str, indices: list, text_doc: object) -> list:  
        """
        Evaluates text entry for puncturation seperating independent clauses.  Returns list of indices where punctuation is found.
        
        Parameters
        ----------
            text : string
                raw text string to be evaluated
            indices : list
                and empty list
        """

        spacing = 20
        start_point = 23
        # punct_pattern = r"(?<=[.!?;])\s*(?=[A-Z])"
        punct_pattern = r"(?<=;)\s*|(?<=[.!?])\s*(?=[A-Z])"
        access = list(re.finditer(punct_pattern, text))

        if access:
            access = list(re.finditer(punct_pattern, text))

            print(f"Punctuation Clauses:    Preceding           Followed")
            print("--------------------------------------------------------")
            for m in access:
                before = text[:m.start()].rstrip().split()[-1]
                after = text[m.end():].lstrip().split()[0]
                time.sleep(1)
                print(f"*{' ' * start_point}{before}{' ' * (spacing - len(before))}{after}{' ' * (spacing - len(after))}")
                indices.append(m.end()) 
            print()
            print(f"+ punctuation indices found:  {indices}")
            print("\n")  
        return indices


    def _get_compound_clause(self, word: str, prev: str, indices: list, index: int, doc: object, spacing):
        spacing = spacing
        current = word.text
        previous = doc[index - 1].text
        matched = "False"

        if word.dep_ in ["appos", "compound"] and doc[index -1].dep_ == "compound"  and str(word.text).istitle():
            if word.ent_type_ or doc[word.i - 1].ent_type_:
                matched = "False"
            
            else:
                matched = "True"
                indices.append(word.idx)

        fields = [
            current,
            word.dep_,
            str(word.head),
            previous if previous else " ",
            prev.dep_ if prev else " ",
            str(prev.head),
            matched,
            "pronoun",
        ]
        print("".join(f.ljust(spacing) for f in fields))
        matched = "False"


        time.sleep(1)
        return indices



    def _get_pronoun_clause(self, word: str, prev: str, indices: list, index: int, doc: object, spacing, root_idx: int):
        """Identifies independent clauses with missing punctuatin and the 2nd clause begins with a pronoun"""
        
        spacing = spacing
        current = word.text
        previous = doc[index - 1].text
        matched = "False"

        if not root_idx:
            root_idx = 0


        if (previous.lower() not in self.conjunctions
            and previous not in self.prepositions
            and previous not in self.auxilaries
            and previous not in self.WH_STARTERS) and current.lower() in self.pronouns:
            print("the previous word is in the conjunction sor otehr lists")

            if index + 1 < len(doc):
                if str(word.dep_) in self.relative_pronouns:
                    print(f"the next words head and the word {str(word.text)} is  a relative pronoun")
                    matched = "False"

                
                if (str(word.dep_) in ["attr", "advmod", "amod", "poss"]
                    or str(word.dep_) in ["dobj", "pobj", "det", "npadvmod", "advmod"]
                    or (doc[index - 1].dep_ in ["mark"] and doc[index - 1].text != "that")):
                    print("the first iff block fired, the word is a mod, or the dep is in dobj, pobj, de, or npadvmod or advmod or the prev is a mark")
                    matched = "False"

                elif (doc[index + 1].head.dep_ != "ROOT" and str(word.text).istitle()  and not str(doc[index-1].text).istitle() and not doc[index-1].dep_ != 'mark'):
                    print(f"the next words head and the word {str(word.text)} is  uppercased")
                    matched = "True"
                    indices.append(word.idx)

                elif doc[index + 1].head.dep_ != "ROOT":
                    print("the next words head is not  a Root")
                    matched = "False"

                # else:
                #     matched = "True"
                #     indices.append(word.idx)



        fields = [
            current,
            word.dep_,
            str(word.head),
            previous if previous else " ",
            prev.dep_ if prev else " ",
            str(prev.head),
            matched,
            "pronoun",
        ]
        print("".join(f.ljust(spacing) for f in fields))
        matched = "False"


        time.sleep(1)
        return indices


    def _get_subject_clauses(self, word:str, prev, indices: list, index: int, root_index:int, text_doc: object, spacing):
        current = word.text
        previous = text_doc[index - 1].text
        distance = [w.dep_ for w in text_doc if w.i > word.i]
        root_distance = [w.dep for w in text_doc if w.i > word.i]
        # distance = [text_doc[index +1].dep_ if index + 1 < len(text_doc) else None, text_doc[index + 2].dep_ if index + 2 < len(text_doc) else None ]
        matched = "False"
        if root_index is not None and word.head.idx == root_index:
            if ("conj" in distance and word.head.dep_ =="ROOT"):
                matched = "True"
                indices.append(word.idx)

            if word.i > 0 and (str(text_doc[word.i - 1].dep_) in ["advmod", "det"] and str(text_doc[word.i - 1].text).istitle()) and word.text.lower() not in self.subordinates:
                matched = "True"
                indices.append(text_doc[word.i - 1].idx)  # split before "The", not before "scenery"

        if word.head.idx > root_index and (
        "ROOT" in root_distance or word.head.dep_ == "parataxis"
    ) and text_doc[word.i - 1].dep_ not in ["aux", "auxpass", "det"]:
            matched = "True"
            indices.append(word.idx)

        fields = [
        current,
        word.dep_,
        str(word.head),
        previous if previous else " ",
        prev.dep_ if prev else " ",
        str(prev.head),
        matched,
        "Noun Subject",
    ]
        print("".join(f.ljust(spacing) for f in fields))
        matched = "False"
        return indices

    
    def get_conjunction_clauses(self, word, prev, indices, index, text_doc, spacing):
        current = word.text
        previous = text_doc[index - 1].text
        matched = "False"

        
        if str(word.dep_) == "conj":


              # 1. Lowercase "and they thought..." -> Protect compound clause (NO SPLIT)
            if word.i > 0 and text_doc[word.i - 1].dep_ in {"cc", "nsubj"} and not word.text.istitle():
                matched = "False"

            # 2. Capitalized conjunction transition -> Treat as new sentence boundary
            elif word.text.istitle() and prev.text not in self.conjunctions:
                matched = "True"
                indices.append(word.idx)
            # if word.pos_ == "VERB" and word.text[0].isupper() and word.i != 0:
            #     matched = "True"
                # indices.append(word.idx)

        
            # elif index +1 < len(text_doc) and str(text_doc[word.i+1].dep_) == "nsubj" and str(text_doc[word.i+1].text.lower()) not in self.subordinates:
            #     matched = "True"
            #     indices.append(word.idx)

        fields = [
        current,
        word.dep_,
        str(word.head),
        previous if previous else " ",
        prev.dep_ if prev else " ",
        str(prev.head),
        matched,
        "Conjunctions",
    ]
        print("".join(f.ljust(spacing) for f in fields))
        matched = "False"
        return indices


    def get_mark_clause(self, word, prev, indices, index, text_doc, spacing):
  
        current = word.text
        previous = text_doc[index - 1].text
        matched = "False"
        # if word.dep_ == "mark" and word.text.lower() not in ("that", "whether"):
        #     if word.head.dep_ in ("ROOT", "ccomp", "xcomp", "advcl"):
        #         matched = "True"
        #         indices.append(word.idx)
        # clause_distance = [w for w in text_doc if w.i > word.i]
        clause_distance = text_doc[word.i + 1:word.i if word.dep_ == "punct" else word.i + 5]
        if word.dep_ == "mark":
            w = word.text.lower()

            # 1. Discourse markers → always split
            # if (w in self.subordinates or w in self.formalities):
            #     if word.i > 1 and w == "that" and text_doc[word.i - 1].text.lower() in ["be", "was", "is", "are"]:
            #         matched = "True"
            #         indices.append(word.idx)
            if w == "that":
                matched == "False"
            if word.i < len(text_doc) and text_doc[word.i + 1].dep_ == "det":
                matched = "False"

            if word.head.dep_ == "advcl" and word.head.text != "that" and text_doc[word.i - 1].text not in self.conjunctions and text_doc[index + 1].dep_ != "mark":
                matched = "True"
                indices.append(word.idx)
            for term in clause_distance:
                if term.dep_ in ["aux", "auxpass", "conj", "ROOT"] and term.head.dep_ == "relcl" and text_doc[word.i-1].text not in ["be", "was", "is", "are"]:
                    matched = "True"
                    indices.append(word.idx)
                        
                            
            # # 2. Subordinate markers → never split
            # elif w in ("that", "whether", "because", "when", "while", "as", "before", "after")\
            #       and (index +1 < len(text_doc) and text_doc[index+1].dep_ not in ["nsubj", "nsubjpass"]):
            #     matched = "False"
            # 3. Adverbial clause markers → split only if head is advcl
            # elif word.head.dep_ == "advcl":
            #     indices.append(word.idx)
            #     matched = "True"
            # 4. Everything else → no split
            else:
                matched = "False"

        fields = [
        current,
        word.dep_,
        str(word.head),
        previous if previous else " ",
        prev.dep_ if prev else " ",
        str(prev.head),
        matched,
        "Mark",
    ]
        print("".join(f.ljust(spacing) for f in fields))
        matched = "False"
        return indices


    
    def get_object_clause(self, word, prev, indices, index, text_doc, spacing):
        current = word.text
        previous = text_doc[index - 1].text
        matched = "False"
        if word.dep_ == "dobj":
            head = word.head
            if head.pos_ == "ROOT":
                matched = "True"
                indices.append(head.idx)

        fields = [
        current,
        word.dep_,
        str(word.head),
        previous if previous else " ",
        prev.dep_ if prev else " ",
        str(prev.head),
        matched,
        "Direct Object",
    ]
        print("".join(f.ljust(spacing) for f in fields))
        matched = "False"
        return indices

    def get_determiner_clause(self, word, prev, indices, index, text_doc, spacing):
        current = word.text
        previous = text_doc[index - 1].text
        matched = "False"
        if word.dep_ == "det":
            if len(text_doc) - index > 2 and ((text_doc[index + 1].dep_ in ["nsubj", "nsubjpass"] or text_doc[index + 2].dep_ in ["nsubj", "nsubjpass"]) and str(word.text).istitle()):
                indices.append(word.idx)
            

        fields = [
        current,
        word.dep_,
        str(word.head),
        previous if previous else " ",
        prev.dep_ if prev else " ",
        str(prev.head),
        matched,
        "Direct Object",
    ]
        print("".join(f.ljust(spacing) for f in fields))
        matched = "False"
        return indices


    def _get_dependent_clause(self, word, prev, indices, index, text_doc, spacing):
        current = word.text
        previous = text_doc[index - 1].text
        matched = "False"

        if word.dep_ == "dep":
            if len(text_doc) - index > 2 and (text_doc[index+1].text in self.subordinates and text_doc[index + 1].dep_ in ["mark"]):
                matched = "True"
                indices.append(word.idx)


                

        fields = [
        current,
        word.dep_,
        str(word.head),
        previous if previous else " ",
        prev.dep_ if prev else " ",
        str(prev.head),
        matched,
        "Direct Object",
    ]
        print("".join(f.ljust(spacing) for f in fields))
        matched = "False"
        return indices

    # def get_prep_clause(self, word, prev, indices, index, text_doc, spacing):
    #     current = word.text
    #     previous = text_doc[index - 1].text
    #     matched = "False"
    #     if word.dep_ == "nsubj" and word.head.dep_ == "ROOT":
    #             if word.i > 0:  # not the first subject
    #                 syntactic_splits.append(word.idx)
    #     if word.dep_ == "prep":
    #         if None:
    #             pass




    def _has_verb_and_subject(self, fragment_text):
        frag_doc = self._nlp(fragment_text)
        has_verb = any(t.pos_ in ("VERB", "AUX") for t in frag_doc)
        has_subject = any(t.dep_ in ("nsubj", "nsubjpass", "expl") for t in frag_doc)
        return has_verb and has_subject
    # def _has_verb_and_subject(self, fragment_text):
    #     frag_doc = self._nlp(fragment_text)
    #     has_verb = any(t.pos_ in ("VERB", "AUX") for t in frag_doc)
    #     has_subject = any(t.dep_ in ("nsubj", "nsubjpass") for t in frag_doc)
    #     return has_verb and has_subject

    def _structured_parts(self, sentence:str, clause = "independent"):
     
        parts = [p.strip() for p in sentence.split(",")]
        if self.strict_pos:
            return parts[1]
        else:
            for i in range(1, len(parts)):
                parts[i] = ", " + parts[i].lstrip()
            return parts

        
    def structure(self, text:str):
        parts = self.get_parts(text)
        tags = nltk.pos_tag(parts)

        return {'words': parts, 'parts_of_speech': tags}


    # def semantic_clause(self, text: str):
    #     doc = self._nlp(text)

    #     root = next((t for t in doc if t.dep_ == "ROOT"), None)
    #     if not root:
    #         return {"main": text, "dependent": None}

    #     # MAIN CLAUSE
    #     main_tokens = [t for t in doc if t.head == root or t == root]
    #     main_clause = " ".join(t.text for t in sorted(main_tokens, key=lambda x: x.i))

    #     # DEPENDENT CLAUSE
    #     dep_tokens = [t for t in doc if t.dep_ in ("mark", "advcl", "ccomp", "xcomp")]
    #     dependent_clause = " ".join(t.text for t in sorted(dep_tokens, key=lambda x: x.i)) or None

    #     return {
    #         "main": main_clause,
    #         "dependent": dependent_clause,
    #         "verbs": self.get_verbs(main_clause),
    #         "objects": self.get_direct_objects(main_clause),
    #         "prep": self.get_prep_complements(main_clause),
    #         "pronouns": self.pronoun_candidates(main_clause)
    #     }

    # def split_clauses(self, text: str) -> List[str]:
    #     """
    #     Split input text into clause strings.
    #     Uses spaCy sentence segmentation then further splits on common conjunctions/punctuation
    #     to isolate independent intent clauses.
    #     """
    #     doc = self._nlp(text)
    #     clauses: List[str] = []
    #     for sent in doc.sents:
    #         sent_text = sent.text.strip()
    #         parts = [p.strip() for p in re.split(r'\band\b|,|;|\s*&\s*', sent_text, flags=re.IGNORECASE) if p.strip()]
    #         clauses.extend(parts)
    #     return clauses

    def split_clauses(self, text: str) -> List[str]:
        """
        Split input text into clause strings.
        Uses spaCy sentence segmentation then further splits on common conjunctions/punctuation
        to isolate independent intent clauses.
        """
        doc = self._nlp(text)
        clauses: List[str] = []
        for sent in doc.sents:
            sent_text = sent.text.strip()
            parts = [p.strip() for p in re.split(r'\band\b|,|;|\s*&\s*', sent_text, flags=re.IGNORECASE) if p.strip()]
            clauses.extend(parts)
        return clauses
    
    def clause_doc(self, clause_text: str):
        """Return a spaCy Doc for the clause (cheap to call; caching optional)."""
        return self._nlp(clause_text)

    def get_prep_complements(self, clause_text: str) -> Dict[str, List[str]]:
        """
        Find prepositional phrases and return mapping: preposition -> [object_texts].
        E.g., {'to': ['checking'], 'for': ['groceries']}
        """
        doc = self.clause_doc(clause_text)
        prep_map: Dict[str, List[str]] = {}
        for token in doc:
            if token.dep_ == "prep":
                objs = [child.text for child in token.children if child.dep_ in ("pobj", "dobj", "obj")]
                if objs:
                    prep_map[token.lemma_.lower()] = objs
        return prep_map

    def get_direct_objects(self, clause_text: str) -> List[str]:
        """Return texts of direct objects (dobj/obj/pobj) found in the clause."""
        doc = self.clause_doc(clause_text)
        return [tok.text for tok in doc if tok.dep_ in ("dobj", "obj", "pobj")]

    def get_noun_chunks(self, clause_text: str) -> List[str]:
        """Return spaCy noun chunks for the clause (useful for multi-word account names)."""
        doc = self.clause_doc(clause_text)
        return [chunk.text for chunk in doc.noun_chunks]

    def get_verbs(self, clause_text: str) -> List[str]:
        """Return verb lemmas found in the clause (useful for action detection)."""
        doc = self.clause_doc(clause_text)
        return [tok.lemma_.lower() for tok in doc if tok.pos_ == "VERB"]

    def pronoun_candidates(self, clause_text: str) -> List[str]:
        """Return pronouns present in clause (lowercased)."""
        doc = self.clause_doc(clause_text)
        return [tok.text.lower() for tok in doc if tok.pos_ == "PRON"]

    def find_account_candidates(self, clause_text: str, account_variants: Dict[str, str]) -> List[Tuple[str, str]]:
        """
        Return list of (original_token_or_chunk, canonical_account_key) pairs for matches found.
        account_variants: mapping variant_lower -> canonical_key (e.g., 'chacking'->'checking').
        The function checks tokens and noun-chunks for multi-word matches.
        """
        matches: List[Tuple[str, str]] = []
        # token-level check
        for tok in self.get_parts(clause_text):
            t = tok.lower().strip()
            if t in account_variants:
                matches.append((tok, account_variants[t]))
        # noun-chunk-level check (captures multi-word names)
        for nc in self.get_noun_chunks(clause_text):
            nc_norm = nc.lower().strip()
            if nc_norm in account_variants:
                matches.append((nc, account_variants[nc_norm]))
        return matches

    def resolve_pronoun(self, pron: str, dialog_state: dict) -> Optional[str]:
        """
        Simple deterministic pronoun resolver hook.
        dialog_state should expose keys like {'last_account': 'checking'}.
        Returns canonical account key or None.
        """
        if not dialog_state:
            return None
        # Basic heuristic: if pronoun is 'it' / 'that' / 'this' / 'them' and last_account exists, return it.
        if pron.lower() in {'it', 'that', 'this', 'them', 'one'}:
            return dialog_state.get('last_account')
        return None



    def get_sentence_structure(self, doc):
        linking_verbs = {"seem", "appear", "taste", "smell", "sound", "feel", "look", "become", "grow"}

        root = None
        for token in doc:
            if token.dep_ == "ROOT":
                root = token
                break

        if root is None:
            return None

        lemma = root.lemma_.lower()

        if lemma == "be":
            verb_type = "be_form"
        elif lemma in linking_verbs:
            verb_type = "linking"
        else:
            verb_type = "action"  # transitive/intransitive collapsed

        subject = None
        dobj = None
        complement = None
        negated = False

        for child in root.children:
            if child.dep_ in ("nsubj", "nsubjpass"):
                subject = child.text
            elif child.dep_ == "dobj":
                dobj = child.text
            elif child.dep_ in ("attr", "acomp"):
                complement = child.text
            elif child.dep_ == "neg":
                negated = True

        return {
            "verb": root.text,
            "lemma": lemma,
            "verb_type": verb_type,
            "subject": subject,
            "object": dobj,
            "complement": complement,
            "negated": negated,
            "passive": "auxpass" in [c.dep_ for c in root.children],
        }




    def extract_semantic_clauses(self, sentence):
        doc = self._nlp(sentence)

        root = None
        for token in doc:
            if token.dep_ == "ROOT":
                root = token
                break

        if not root:
            return [sentence]  # fallback

        # Collect tokens belonging to the main clause
        main_clause_tokens = []
        dependent_tokens = []

        for token in doc:
            if token.head == root or token == root:
                main_clause_tokens.append(token)
            elif token.dep_ in ("mark", "advcl", "ccomp", "xcomp"):
                dependent_tokens.append(token)
            elif token.dep_ in ("npadvmod", "obl"):
                # modifiers go with the dependent clause if they appear before ROOT
                if token.i < root.i:
                    dependent_tokens.append(token)
                else:
                    main_clause_tokens.append(token)
            else:
                # everything else goes to main clause by default
                main_clause_tokens.append(token)

        # Build text
        main_clause = " ".join([t.text for t in sorted(main_clause_tokens, key=lambda x: x.i)])
        dependent_clause = " ".join([t.text for t in sorted(dependent_tokens, key=lambda x: x.i)])

        clauses = []
        if dependent_clause:
            clauses.append(dependent_clause)
        clauses.append(main_clause)

        return clauses


if __name__ == "__main__":
    test_cases = [
        "Can I get last months request"
    ]
    
    from typing import List, Dict, Tuple, Optional

    def split_clauses(self, text: str) -> List[str]:
        """
        Split input text into clause strings.
        Uses spaCy sentence segmentation then further splits on common conjunctions/punctuation
        to isolate independent intent clauses.
        """
        doc = self._nlp(text)
        clauses: List[str] = []
        for sent in doc.sents:
            sent_text = sent.text.strip()
            parts = [p.strip() for p in re.split(r'\band\b|,|;|\s*&\s*', sent_text, flags=re.IGNORECASE) if p.strip()]
            clauses.extend(parts)
        return clauses

    def clause_doc(self, clause_text: str):
        """Return a spaCy Doc for the clause (cheap to call; caching optional)."""
        return self._nlp(clause_text)

    def get_prep_complements(self, clause_text: str) -> Dict[str, List[str]]:
        """
        Find prepositional phrases and return mapping: preposition -> [object_texts].
        E.g., {'to': ['checking'], 'for': ['groceries']}
        """
        doc = self.clause_doc(clause_text)
        prep_map: Dict[str, List[str]] = {}
        for token in doc:
            if token.dep_ == "prep":
                objs = [child.text for child in token.children if child.dep_ in ("pobj", "dobj", "obj")]
                if objs:
                    prep_map[token.lemma_.lower()] = objs
        return prep_map

    def get_direct_objects(self, clause_text: str) -> List[str]:
        """Return texts of direct objects (dobj/obj/pobj) found in the clause."""
        doc = self.clause_doc(clause_text)
        return [tok.text for tok in doc if tok.dep_ in ("dobj", "obj", "pobj")]

    def get_noun_chunks(self, clause_text: str) -> List[str]:
        """Return spaCy noun chunks for the clause (useful for multi-word account names)."""
        doc = self.clause_doc(clause_text)
        return [chunk.text for chunk in doc.noun_chunks]

    def get_verbs(self, clause_text: str) -> List[str]:
        """Return verb lemmas found in the clause (useful for action detection)."""
        doc = self.clause_doc(clause_text)
        return [tok.lemma_.lower() for tok in doc if tok.pos_ == "VERB"]

    def pronoun_candidates(self, clause_text: str) -> List[str]:
        """Return pronouns present in clause (lowercased)."""
        doc = self.clause_doc(clause_text)
        return [tok.text.lower() for tok in doc if tok.pos_ == "PRON"]

    def find_account_candidates(self, clause_text: str, account_variants: Dict[str, str]) -> List[Tuple[str, str]]:
        """
        Return list of (original_token_or_chunk, canonical_account_key) pairs for matches found.
        account_variants: mapping variant_lower -> canonical_key (e.g., 'chacking'->'checking').
        The function checks tokens and noun-chunks for multi-word matches.
        """
        matches: List[Tuple[str, str]] = []
        # token-level check
        for tok in self.get_parts(clause_text):
            t = tok.lower().strip()
            if t in account_variants:
                matches.append((tok, account_variants[t]))
        # noun-chunk-level check (captures multi-word names)
        for nc in self.get_noun_chunks(clause_text):
            nc_norm = nc.lower().strip()
            if nc_norm in account_variants:
                matches.append((nc, account_variants[nc_norm]))
        return matches

    def resolve_pronoun(self, pron: str, dialog_state: dict) -> Optional[str]:
        """
        Simple deterministic pronoun resolver hook.
        dialog_state should expose keys like {'last_account': 'checking'}.
        Returns canonical account key or None.
        """
        if not dialog_state:
            return None
        # Basic heuristic: if pronoun is 'it' / 'that' / 'this' / 'them' and last_account exists, return it.
        if pron.lower() in {'it', 'that', 'this', 'them', 'one'}:
            return dialog_state.get('last_account')
        return None