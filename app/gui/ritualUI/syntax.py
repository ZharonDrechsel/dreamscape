# -*- coding: utf-8 -*-
"""
Created on Sun Nov 16 22:41:47 2025

@author: zdrec
"""

import spacy # type: ignore
import nltk
import re

# Assuming these are defined elsewhere in your code
conj = ["and", "but", "or", "if", "because", "when", "while", "although"]
preps = ["for", "after", "before", "during", "with", "without"]
aux = ["can", "could", "will", "would", "may", "might", "shall", "should", "must"]
pron = ["i", "we", 'they', 'them', 'us', 'me', 'my', 'out']

ACCOUNTING_TARGETS = {"accounts", "balances", "transactions", "ledger"}
SYSTEM_TARGETS = {"settings", "profile", "theme", "preferences"}
COMM_TARGETS = {"messages", "notifications", "inbox"}

ACCOUNTING_TARGETS = ['accounts receivable', 'prepaid insurance', 
                      'prepaid rent', 'equipment office', 'equipment production', 
                      'accumulated depreciation_electronics', 
                      'accumulated depreciation vehicle', 'accumulated depreciation equipment office', 
                      'accumulated depreciation equipment production', 'accumulated depreciation property', 
                      'credit cards', 'accounts payable', 
                      'short term loans', 'long term loans', 'unearned fees', 
                      'taxes payable', 'wages payable', 'common stock', 
                      'retained earnings', 'net income', 'dividends', 'owners draw', 
                      'salary', 'interest', 'sales revenue', 'rent income', 
                      'capital gains', 'tax returns', 'commission and bonuses', 
                      'maintenance and repairs',  'property tax',
                      'vehicle expense', 'supplies expense', 'office equipment expense',
                      'production equipment expense', 
                      'electronics expense', 'property expense', 
                      'depreciation property', 'depreciation office equipment', 
                      'depreciation vehicle', 'depreciation electronics', 
                      'depreciation production equipment', 'cost of goods sold', 
                      'payroll tax', 'advertising and marketing',
                      'bank fees', 'professional fees', 'income account', 'income accounts', 'expense accounts', 'expense account']

class Syntax:
    WH_STARTERS = {"who","what","where","when","why","how","which","whom","whose"}
    REQ_STARTERS = {"can","could","will","would","may","might","shall","should","must",
            "do","does","did","is","are","was","were","have","has","had"}
    COMMAND_VERBS = {"deposit", "withdraw", "transfer", "show", "display", "list", 
                 "add", "remove", "update", "delete", "calculate", "check", "make"}
    _nlp = None  # Class variable to cache spaCy model
    
    
    @classmethod
    def get_nlp(cls):
        """Load spaCy model once and cache it"""
        if cls._nlp is None:
            cls._nlp = spacy.load("en_core_web_lg")
        return cls._nlp
    
    def __init__(self, sentence):
        self.sentence = sentence
        self.transformation = None
        self.pattern = None
        self.elements = []
        self.parts = []
        self.morphology = []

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
        if first in self.COMMAND_VERBS: # specific for accounting
            print(F"command verg {first} identified - returning 'imperative")
            return 'imperative'
        if first == "what" and len(doc) > 1 and doc[1].lower_ in {"a","an"}:
            print(f"identified word '{first}' follwoed by 'am'.\nreturning exlamitive!!!")
            return 'exclamative'
        if first == "how" and len(doc) > 1:
            print(f"identified word '{first}'")
            second_token = doc[1]
            if second_token.pos_ == "ADJ":
                print(f" the word '{first}' is followed by an ADJ.\nReturning exlamative!!!")
                return 'exclamative'
            
        if first == 'please' and len(doc) > 1 and second in self.COMMAND_VERBS:
            print(f" first word 'please' : returning request")
            return 'polite_request'
        second_pos = doc[1].pos_ if len(doc) > 1 else None
        if first == 'please' and len(doc) > 1 and second_pos.lower() == 'verb':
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
    
    # def get_morphology(self, phrase):
    #     doc  = self._nlp(phrase)

    #     morphology = {}
    #     start = 0
    #     word_one = None
    #     for index, char in enumerate(phrase):
    #         if char == ' ':
    #             word = phrase[start:index]
    #             if word:
    #                 if word_one:
    #                     if f"{word_one} {word}" in ACCOUNTING_TARGETS:
    #                         if f"{word_one} {word}" not in morphology:
    #                             morphology[(f"{word_one} {word}")] = ('',0)
    #                 if word not in morphology:
    #                     morphology[word] = ('', 0)
    #                 word_one = word
    #             start = index + 1

    #     for i, (w, v) in enumerate(morphology.items(), start = 0):
    #         for part in doc:
    #             if w == part:
    #                 morphology[w] = (w.pos_, 0)
    #     # if start < len(phrase):
    #     #     morphology[phrase[start:]]
    #     return morphology
    
    def get_parts(self, phrase):
        """Simple tokenizer - splits on spaces"""

        my_tokes = []
        start = 0
        word_one = None
        for index, char in enumerate(phrase):
            if char == ' ':
                word = phrase[start:index]
                if word:
                    if word_one:
                        if f"{word_one} {word}" in ACCOUNTING_TARGETS:
                            my_tokes.append(f"{word_one} {word}")
                    my_tokes.append(word)
                    word_one = word
                start = index + 1

        if start < len(phrase):
            my_tokes.append(phrase[start:])
        self.parts
        return my_tokes
    
    def get_morphology(self, sentence: str):
        pos_map = {}
        phrase_doc = self._nlp(sentence)
        
        for word in phrase_doc:
            tag = word.pos_ 
            if word not in pos_map:
                pos_map[word] = tag
                
    def get_dependencies(self, sentence):
        dep_map = {}
        phrase_doc = self._nlp(sentence)

        for word in phrase_doc:
            dep = word.dep_
            if word not in dep_map:
                dep_map[word] = dep
        return dep_map

    def get_complex_structure(self, sentence):
        """
        Extracts embedded question/request from complex sentences.
        E.g., "If I leave, who will be in charge" → "who will be in charge"
        """

        parts = []
        my_tokes = self.get_parts(sentence)
        if not my_tokes:
            return None
            
        if my_tokes[0].lower() in conj or my_tokes[0].lower() in preps or my_tokes[0].lower() in aux:
            # Check for comma-separated structure
            print(f"the word {my_tokes[0]} was found in one of the lists.")
            pattern = r'^\s*\S.*\S?\s*,\s*\S.*\S?\s*$'
            check = bool(re.match(pattern, sentence))
           
            if check:
                print(f" the tokens match the pattern {pattern}")
                if my_tokes[0].lower() in preps or my_tokes[0].lower() in conj:
                    parts = [p.strip() for p in sentence.split(",")]
                    return parts[1]
            else:
                # No comma - search for wh-word or modal within sentence
                print("checking complex pattterns")
                pattern = r'\b' + '|'.join(re.escape(word) for word in conj + preps + aux + pron) + r'\b'
                match = re.search(pattern, sentence, re.IGNORECASE)
                test = '|'.join(word for word in conj + preps + aux + pron)
                print(test)
                
                if match:
                    # Find first wh-word or modal and return from there
                    print(f"found a match for the pattern {pattern} at index {match.start()}")
                    print("prepositinoal match")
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
                    if modal_index is not None and my_tokes[modal_index - 1].lower() in ['i', 'we', 'they', 'he', 'she']:
                        start = max(0, modal_index - 1)
                        return " ".join(my_tokes[start:])
                    if wh_index is not None:
                        return " ".join(my_tokes[wh_index:])
                    elif modal_index is not None:
                        return " ".join(my_tokes[modal_index:])
        return None
    
    
    def structure(self, text:str):
        parts = self.get_parts(text)
        tags = nltk.pos_tag(parts)

        return {'words': parts, 'parts_of_speech': tags}





if __name__ == "__main__":
    test_cases = [
        "Can I get last months request"
    ]
    
    # for test in test_cases:
    #     s = Syntax(test)
    #     s.analyze_transformation()
    #     print(f"{test}\n  → {s.transformation}\n")