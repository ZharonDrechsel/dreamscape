# -*- coding: utf-8 -*-
"""
Created on Sun Nov 16 22:41:47 2025

@author: zdrec
"""



from PySide6.QtCore import QObject, Signal
from datetime import date, datetime
import numpy as np
from typing import List, Dict, Tuple, Optional

import re
import nltk
import string
## custom import
from .gui.ritualUI.syntax import Syntax
from .gui.ritualUI import context
from .gui.ritualUI import emotional_state as ems
from .gui.ritualUI import vocabulary as vocab
from .gui.ritualUI import _semantics as terms

POL_REQ = 'please'
WH = re.compile(r"^(who|what|where|when|why|how)\b", re.I)
REQ_YOU = re.compile(r"\b(can|could|will|would|may|might|should|shall|must)\s+you\b", re.I)
REQ_SELF = re.compile(r"\b(can|could|may|might|should|shall|must|do|would)\s+I\b", re.I)
REQ_WE = re.compile(r"\b(can|could|should|will|would|may|might|shall|must)\s+we\b", re.I)
MODAL = re.compile(r"^(can|could|will|would|may|might|should|shall|must|is)\b", re.I)



# _______________________ VOCABULARY __________________________



# Determiners for questions
WH_STARTERS = ["who","what","where","when","why","how","which","whom","whose"]

# Determiners for requests
REQ_STARTERS = ["can","could","will","would","may","might","shall","should","must",
            "do","did","is","are","was","were","have","has","had"]

# Determiners for Commands
COMMAND_VERBS = ["deposit", "withdraw", "transfer", "list", 'purchase', 
                  "calculate", "check", 'pay', 'determine', 'execute', 'provide',
                   'find', 'search', 'locate', 'try', 'forget', 'undo', 'project', 'explain',
                    'describe', 'give' ]


MODIFICATION  =        ['change', 'set', 'modify', 'adjust', 'update', 'alter', 'revise','edit'] 
CREATION =             ['new', 'add', 'create', 'enter', 'insert', 'record']
DELETION =             ['delete', 'remove', 'cut', 'erase', 'clear', 'drop', 'cancel']
RETRIEVAL =            ['view', 'see', 'get', 'show', 'display', 'list;', 'find', 'search', 'lookup', 'check', 'project']
ANALYSIS =             ['calculate', 'compute', 'analyze', 'summarize', 'total', 'compare']
NAVIGATION =           ['open', 'close', 'go to', 'switch to', 'navigate']
CONFIRMATION_CONTROL = ['confirm', 'cancel', 'undo', 'save', 'apply']
ORIENTATION =          [ 'start', 'begin', 'lost', 'first', 'confused', 'guide', 'guidance',
                        'orientation',  'getting started', 'where to start', 'not sure',
                        'do first', 'what first', 'what to to', 'get started', 'where to start']


# ── Target map ────────────────────────────────────────────────────
# Sub-department targets within accounting (extend for others later)
# Each key is a target. Values VOTE for that target.


OPERATIONS = ['create', 'retrieve', 'update', 'delete', 'analyze', 'navigate', 'confirm', 'cancel', 'undo', 'save', 'apply',
              'bought', 'spent', 'paid', 'purchased', 'grabbed', 'picked up', 'received', 'earned', 'deposited', 'got paid', 'received', 'earned', 'got paid', 'deposited',
              'calculate', 'compute', 'analyze', 'summarize', 'total', 'compare', 'open', 'close', 'go to', 'switch to', 'navigate', 'confirm', 'cancel', 'undo', 'save', 'apply',
              ]
CASUAL_ACTIONS = {
    # purchase/spend implies create + transaction
    'bought':       ('create', 'transactions'),
    'spent':        ('create', 'transactions'),
    'paid':         ('create', 'transactions'),
    'purchased':    ('create', 'transactions'),
    'grabbed':      ('create', 'transactions'),
    'picked up':    ('create', 'transactions'),
    # income implies create + income
    'received':     ('create', 'income'),
    'earned':       ('create', 'income'),
    'got paid':     ('create', 'income'),
    'deposited':    ('create', 'transactions'),
}

OPERATIONS = [MODIFICATION, RETRIEVAL, DELETION, ANALYSIS, NAVIGATION, CONFIRMATION_CONTROL]

class Interpreter(QObject):

    '''
        Data class serves as an account based data stream to manage and inialize data flow across the application.
        It serves as a cetranized flow for notifications, info updates, and data managemnt across the application.
        
        
    '''
   
    active = Signal(bool)
    request = Signal(dict)    


    def __init__(self, interaction: str, data_stream = None):
        """
        Parameters
        ---------
        ledger : class
            Ledger class instance for transaction and account management
        Attributes
        --------
            self.file_manager : class
                ledger class instance for transaction and account management
            self.skyline : class
                skyline class instance for header and notification managemnt
        """
        super().__init__()

        self.utterance = interaction
        self.data_stream = data_stream if data_stream else None
        self.punctuation = nltk.download("punct", quiet=True)
        self.parts_of_speech = vocab.PARTS_OF_SPEECH
        self.req_starters = vocab.REQUEST_STARTERS

        self.morphology = None
        self.confidence = None
        self.expression = None
        self.perlocution = None
        self.context = {}
        self.semantics = {}
        
        self.syntax = {"objective" : None, "modal" : False,  "verb_phrase" : [],  
                       "nount_phrase" : [], "parts" : [], 'pos' : []}


        self.syntax_analyzer = Syntax(self.utterance, 
                                      parts_of_speech=self.parts_of_speech, 
                                      semantic_package=vocab.TERM_PACKAGE, 
                                      strict_pos=True)
        
        self._nlp = self.syntax_analyzer._nlp
 

                

    def translate(self, tracker_id = 0):
        print()
        print("ENTERING INTERPRETATION MODEL")
        print("-----------------------------")
        print()

        tokens = self.syntax_analyzer.get_parts(self.utterance, extension = vocab.ACCOUNTING_FIELDS)
        print(tokens)
        normalized = terms.normalize(tokens)
        print(normalized)
        pos = nltk.pos_tag(normalized)
        print(pos)
        
        self.syntax['parts'] = normalized
        self.context['expressions'] = pos
        self.syntax['pos'] = pos
        
        inflections = self.get_freqs()
        objective, transformation = self.analyze_transformation(mode = 'complex', parts = pos)
        emotional = ems.sense_emotional_state(utterance=self.utterance, 
                                             mood=transformation, objective=objective.value)

        
        self.syntax['objective'] = objective
        print(f"Utterance ID -- {tracker_id} Objective: {objective}")
        
        print("Parts of Speech")
        print("---------------")
        print(inflections)
        for item in pos:
            print(f"{item[0]} -- {item[1]}")

        folders = self.data_stream.retrieve_file_folders()
        self.collect_elements(freqs=inflections)
        for term in inflections.keys():
            for field, values in folders.items():
                self.match_targets(values, term, field)
        
        print("Bulding contextual library....")
        print()
        
        intent = self._extract_role(normalized)

        print("INHERITANCE")
        print("-----------")
        print()
        
        # nltk.download("punct", quiet=True)
        clean_tokens = [
            token.strip(string.punctuation)  # Remove leading/trailing punctuation
            for token in normalized
            if token.strip(string.punctuation)  # Skip empty results
]
        system = context.internalize(
            clean_tokens,
            self.context,
            cycles = 5,
            utterance_id = tracker_id
        )

        print(F"Routing -- {type(system)}")
        print("-------------------------")
        print()
        
        for key, value in system.items():
            print(f"{key} -- {value}")
        
        print()
        print("-SOCIAL INHERITANCE")
        print("-------------------")
        
        social = context.conversational_context(
            utterance=self.utterance.lower(),
            sentence_parts=clean_tokens,
            files = self.context,
            cycles = 3,
            utterance_id= tracker_id
        )

        print(f"Soocial Context -- {type(social)} ")
        print("----------------------------------")
        print()
        
        for key, value in social.items():
            print(f"{key} -- {value}")

        print()
        print("Applyinig context")
        print("-----------------")
        print()
        return self.interpret_context(intent, system, social, pos, inflections, objective, emotional)


    def interpret_context(self, intent, system, social, pos, inflections, objective, emotional):
        
        key = next(iter(social))
        access = next(iter(system))
        
        social[key]['utterence'] = self.utterance
        votes = system[access]['votes']
        social_ques = social[key]['confidence']
        
        if 'income' in votes and ('accounts' in votes or 'transactions' in votes):
            target = system[access].get('target')
            if votes[target] < .5 and 'employment' in social_ques:
                system[access]["target"] = "income"
        
        if intent:
            system[access]['intent'] = intent 
        else:
            intent = terms.resolve_intent(pos, inflections, self.req_starters)
            system[access]['intent'] = intent 
     
        system[access]['role'] = vocab.KNOWLEDGE[intent] if intent else None
        social[key]['objective'] = objective

        topic = terms.resolve_topic(system, access, self.context)
        social[key]['topic'] = topic
        
        if not social[key]['perlocutionary_act']:
            social[key]['perlocutionary_act'] = self.perlocution if self.perlocution else "information"
        if not social[key]['topic']:
            social[key]['topic'] = self.get_noun_chunks(self.utterance)

        self.semantics['target'] = system[access]['target'] if 'target' in system[access] else None
        self.semantics['department'] = system[access]['department'] if 'department' in system[access] else None
        self.semantics['receiver'] = system[access]['receiver'] if 'receiver' in system[access] else None
        terms.process_vestigial_context(self.syntax, self.semantics, self.context)


        state = emotional["emotional_state"]
        
        social[key]["emotional_state"] = emotional["heritage"]
        social[key]["behavioral_emotion"] = state[0]
        social[key]["vocal_emotion"] = state[1]
        social[key]["dormant_emotion"] = state[2]
        
        return system, social, emotional

    
    def check_interoggative(self, phrase, pos = None):
        """
        Classifies interrogatives into 'question' (wh-) or 'request' (modal).
        Returns: 'question', 'request', or None
        """
        parts = self.syntax_analyzer.get_parts(phrase)
        if parts[0].lower() == 'please':
            for base in OPERATIONS:
                if len(parts) > 1 and parts[1] in base:
                    self.perlocution = 'operations'
                else:
                    self.perlocution = "information"
            return 'request'
        if parts[0].lower() == "where":
            self.perlocution = "information"
            return 'question'
        phrase = phrase.strip() 
        if WH.match(phrase) and REQ_SELF.search(phrase):
            print("found wh starter")
            self.perlocution = 'guidance'
            return 'question'
        if REQ_YOU.search(phrase):
            print("found REQ_YOU starter")
            self.perlocution = "information"  # default
            for item in pos:
                if item[1] == 'VB':
                    self.perlocution = "operations"
                    break
            return "request"
        if REQ_SELF.search(phrase): 
            print("found REQ_SELF stertter")
            self.perlocution = 'information'
            return "question" 
        if REQ_WE.search(phrase):
            print("found REQ_ME starter") 
            self.perlocution = 'information'
            return "question" 
        if WH.match(phrase): 
            print("found WH starter")
            self.perlocution = 'information'
            return "question" 
        if MODAL.search(phrase): 
            print("the phrase is a modal question")
            self.perlocution = 'confirmation'
            self.syntax['modal'] = True
            return "question"

        return None

    def analyze_transformation(self, extension = None, mode = None, parts = None):
        """
        Sentence Analysis for purpose statement or 'objective'. 
        This method determines objective through syntax conditions
        Set self.objective: 'question', 'request', 'statement', 'exclamative', or 'command'
        """
        sentence = self.utterance.strip().lower()
        tokens = parts
        transformation = None
        print()
        print("--PROCESSING OBJECTIVE--")
        print()
        if sentence.endswith("?"):
            transformation = self.check_interoggative(sentence, tokens)
            if transformation in ['request', 'help_request', 'choice_request', 'personal_request', 'system_request']:
                self.syntax["objective"] = StatementObjective.REQUEST
            elif transformation == 'question':
                self.syntax["objective"] = StatementObjective.QUESTION
            else:
                self.syntax["objective"] = StatementObjective.QUESTION 
        else:
            # No question mark - need to analyze structure
            print("The sentence is NOT a question")
            extracted = self.syntax_analyzer.get_complex_structure(sentence)
            print(f"reestructured -- {extracted}")
            check_sentence = extracted if extracted else sentence
            transformation = self.syntax_analyzer.analyze_syntax(check_sentence)
            
            ## Assign self.objecitve state
            if transformation == 'polite_request':
                print("the complex structrure is a Request")
                self.syntax["objective"] = StatementObjective.REQUEST
                self.perlocution = "operations"
            elif transformation == 'interrogative':
                print("The complex structure is a question")
                transformation = self.check_interoggative(check_sentence, tokens)
                if transformation:
                    if transformation == 'question':
                        self.syntax["objective"] = StatementObjective.QUESTION
                    elif transformation in ['request', 'help_request', 'choice_request', 'personal_request', 'system_request']:
                        print("The pattern is identified as a request")
                        self.syntax["objective"] = StatementObjective.REQUEST
                    else:
                        print("The pattern was undetermined and set to request")
                        self.syntax["objective"] = StatementObjective.REQUEST
            elif transformation == 'exclamative':
                print("The pattern is identified as a decliration")
                self.syntax["objective"] = StatementObjective.DECLARATION
                self.perlocution = "acknowledgements"
            elif transformation == 'imperative':
                print("the pattern is identified as a command ")
                self.syntax["objective"] = StatementObjective.COMMAND
                self.perlocution = "operations"
            else:
                print("the pattern is identified as a statemen")
                self.syntax["objective"] = StatementObjective.STATEMENT
                self.perlocution = "acknowledgements"
    
        print(f"Sentance objected set to {self.syntax["objective"]}")
        print("Finalized Objective...........")
        return self.syntax['objective'], transformation


    def collect_elements(self, freqs:dict):
        nums = []
        dates= []
        inflections = freqs
        
        for term in inflections.keys():
            float_verification = terms.verify_numeric(term)
            if float_verification:
                nums.append(term)
        self.context['float_value'] = nums

        for term in inflections.keys():
            date_verification = terms.check_for_date(term)
            if date_verification:
                dates.append(term)
        self.context['date'] = dates
             
        
        deps = self.syntax_analyzer.get_dependencies(self.syntax['parts'])
        if 'dependencies' not in self.context:
            self.context['dependencies'] = deps



    def _extract_role(self, parts):
        """
        Scans parts for action verbs and returns normalized role.
        Checks casual actions first, then your existing verb lists.
        """
        for word in parts:
            if word in vocab.CASUAL_ACTIONS:
                return vocab.CASUAL_ACTIONS[word][0]
            if word in ORIENTATION:
                return 'orientation'
            if word in vocab.MODIFICATION:
                return 'revise'
            if word in vocab.CREATION:
                return 'create'
            if word in vocab.DELETION:
                return 'delete'
            if word in vocab.RETRIEVAL:
                return 'retrieve'
            if word in vocab.ANALYSIS:
                return 'analyze'
            if word in vocab.NAVIGATION:
                return 'navigate'
            if word in vocab.CONFIRMATION_CONTROL:
                return 'confirm'
        return None

    def get_freqs(self):
        string = ' '.join(self.syntax['parts'])
        doc = self._nlp(string)
        freqs = {}
        for i, token in enumerate(doc, start = 0):
            if token not in freqs:
                freqs[token.text] = (token.pos_, 0)
        return freqs

    def interpret_intent(self):
        if self.semantics["intent"]:
            if self.semantics["intent"] in vocab.MODIFICATION:
                self.semantics["intent"]= 'update'



    def create_library(self, word):
    
        """
        String processing for labels, names, codes or any defining informaton.
        This function extracts meaning from the ledger by matching data
        folders and identifying information.  
        """
        for field, values in vocab.SEARCHABLE_FIELDS:
            self.match_targets(values, word, field)


    def match_targets(self, data, token, field):
        standardized = {}
        if field not in self.context:
            self.context[field] = []
        for name in data:
            if isinstance(name, str):
                clean = name.replace("_", " ").lower().strip()
                standardized[name] = clean  # map clean user input -> original field name
                if token.lower() == clean:
                    if name not in self.context[field]:
                        self.context[field].append(name)
        return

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
        doc = self._nlp(clause_text)
        chunks =  [chunk.text for chunk in doc.noun_chunks]

        for w in chunks:
            if w.lower() in ["i", "my", "our", "mine", "you", "your", 'it', 'that', 'this', 'them', 'one']:
                chunks.pop(chunks.index(w))
                return chunks[0]
        return chunks[0]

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
        for tok in self.syntax_analyzer.get_parts(clause_text):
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



from enum import Enum 
class StatementObjective(Enum): 
    COMMAND = "command" 
    REQUEST = "request" 
    QUESTION = "question"
    STATEMENT = "statement"
    DECLARATION = "declaration"


