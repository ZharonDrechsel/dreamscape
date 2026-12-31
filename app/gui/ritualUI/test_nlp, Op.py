from typing import List, Dict, Tuple, Optional
import spacy
import re

# def get_parts(phrase, extension = None):
#     """Simple tokenizer - splits on spaces"""

#     my_tokes = []
#     start = 0
#     word_one = None
#     for index, char in enumerate(phrase):
#         if char == ' ':
#             word = phrase[start:index]

#             my_tokes.append(word)
#             start = index + 1

#     if start < len(phrase):
#         my_tokes.append(phrase[start:])
#     return my_tokes


# def get_splits(sent_text):
#     split_checks = []

#     split_checks = [p.strip() for p in re.split(r'\bto\b|,|;|\s*&\s*', sent_text, flags=re.IGNORECASE) if p.strip()]
    
#     if not split_checks:
#         split_checks = [p.strip() for p in re.split(r'\binto\b|,|;|\s*&\s*', sent_text, flags=re.IGNORECASE) if p.strip()]
    
#     if not split_checks:
#         [p.strip() for p in re.split(r'\bfor\b|,|;|\s*&\s*', sent_text, flags=re.IGNORECASE) if p.strip()]

#     return split_checks

# text = "I have been late paying all my bills."
# _nlp = spacy.load("en_core_web_lg")
# def split_clauses(text: str) -> List[str]:
#     """
#     Split input text into clause strings.
#     Uses spaCy sentence segmentation then further splits on common conjunctions/punctuation
#     to isolate independent intent clauses.
#     """
#     doc = _nlp(text)
#     clauses: List[str] = []
#     for sent in doc.sents:
#         sent_text = sent.text.strip()
#         parts = get_splits(sent_text)
#         clauses.extend(parts)
#     return clauses

# def clause_doc(clause_text: str):
#     """Return a spaCy Doc for the clause (cheap to call; caching optional)."""
#     return _nlp(clause_text)

# def get_prep_complements(clause_text: str) -> Dict[str, List[str]]:
#     """
#     Find prepositional phrases and return mapping: preposition -> [object_texts].
#     E.g., {'to': ['checking'], 'for': ['groceries']}
#     """
#     doc = clause_doc(clause_text)
#     prep_map: Dict[str, List[str]] = {}
#     for token in doc:
#         if token.dep_ == "prep":
#             objs = [child.text for child in token.children if child.dep_ in ("pobj", "dobj", "obj", "conj")]
#             if objs:
#                 prep_map[token.lemma_.lower()] = objs
#     return prep_map

# def get_direct_objects(clause_text: str) -> List[str]:
#     """Return texts of direct objects (dobj/obj/pobj) found in the clause."""
#     doc = clause_doc(clause_text)
#     return [tok.text for tok in doc if tok.dep_ in ("dobj", "obj", "pobj")]

# def get_noun_chunks(clause_text: str) -> List[str]:
#     """Return spaCy noun chunks for the clause (useful for multi-word account names)."""
#     doc = clause_doc(clause_text)
#     chunks =  [chunk.text for chunk in doc.noun_chunks]

#     for w in chunks:
#         if w.lower() in ["i", "my", "our", "mine", "you", "your", 'it', 'that', 'this', 'them', 'one']:
#             chunks.pop(chunks.index(w))
#             return chunks
#     return chunks

# def get_verbs(clause_text: str) -> List[str]:
#     """Return verb lemmas found in the clause (useful for action detection)."""
#     doc = clause_doc(clause_text)
#     return [tok.lemma_.lower() for tok in doc if tok.pos_ == "VERB"]

# def pronoun_candidates(clause_text: str) -> List[str]:
#     """Return pronouns present in clause (lowercased)."""
#     doc = clause_doc(clause_text)
#     return [tok.text.lower() for tok in doc if tok.pos_ == "PRON"]

# def find_account_candidates(clause_text: str, account_variants: Dict[str, str]) -> List[Tuple[str, str]]:
#     """
#     Return list of (original_token_or_chunk, canonical_account_key) pairs for matches found.
#     account_variants: mapping variant_lower -> canonical_key (e.g., 'chacking'->'checking').
#     The function checks tokens and noun-chunks for multi-word matches.
#     """
#     matches: List[Tuple[str, str]] = []
#     # token-level check
#     for tok in get_parts(clause_text):
#         t = tok.lower().strip()
#         if t in account_variants:
#             matches.append((tok, account_variants[t]))
#     # noun-chunk-level check (captures multi-word names)
#     for nc in get_noun_chunks(clause_text):
#         nc_norm = nc.lower().strip()
#         if nc_norm in account_variants:
#             matches.append((nc, account_variants[nc_norm]))
#     return matches

# def resolve_pronoun(pron: str, dialog_state: dict) -> Optional[str]:
#     """
#     Simple deterministic pronoun resolver hook.
#     dialog_state should expose keys like {'last_account': 'checking'}.
#     Returns canonical account key or None.
#     """
#     if not dialog_state:
#         return None
#     # Basic heuristic: if pronoun is 'it' / 'that' / 'this' / 'them' and last_account exists, return it.
#     if pron.lower() in {'it', 'that', 'this', 'them', 'one'}:
#         return dialog_state.get('last_account')
#     return None


# # test = split_clauses(text)
# # print(test)

# # tokes = get_parts(text)
# # print(tokes)

# doc  = _nlp(text)

# for tok in doc:
#     print(f"word: {tok} -- dependancy: {tok.dep_}")
# # variants = {"checking": 0}
# # # for word in doc.sents:
# # #     print(doc.)

# # test1 = get_noun_chunks(text)
# # print(test1)

# # test2 = pronoun_candidates(text)
# # print(test2)
# # for tok in doc:
# #     print(f"word: {tok}-=pos: {tok.pos_}")

# # for item in test1:
# #     if 'balances' in item:
# #         print("found a single word")


# # test3 = get_direct_objects(text)
# # test4 = get_prep_complements(text)
# # test5 = get_verbs(text)

# # print(f"Verbs -- {test5}")
# # print(f"direct objects -- {test3}")
# # print(f"prepostions -- {test4}")

# # dep stucturs include verb, poss pronoun, amod or compount, dobjec, prep, pobj
# text = text.lower()
# parts = get_parts(text.lower())
# splits = split_clauses(text)
# verb = get_verbs(text)
# noun_phrase = get_noun_chunks(text)
# prep = get_prep_complements(text)
# prn = pronoun_candidates(text)
# additional_info = None
# if prep and 'to' in prep:
#     additional_info = f'to {prep['to']}'
# elif prep and 'for' in prep:
#     additional_info = f'for {prep['for']}'
# objective = "request"
# print(f"parts:  {parts}")
# print(f"splits:  {splits}")
# print(f"verbs:  {verb}")
# print(f"nounts:  {noun_phrase}")
# print(f"prepositions:  {prep}")
# print(f"pronouns:  {prn}")
# command_package = f"The user is making a{objective  if objective else 'statement'} to {verb[0]} {noun_phrase[0]} {next(iter(prep)) + ' ' + noun_phrase[1] if prep and (noun_phrase and len(noun_phrase) > 1) else  noun_phrase if len(noun_phrase) > 1 else ''}"
# print(command_package)


# patterns=["I", "II", "III", "IV"]

links = ["It seems like my balances aren't matching up.",
         "I feel pretty upset about not making my finanical goals this month",
         "the ledger appears to have some errors in last months entries."]


X=["The requested form is ready for you in the ledger.",
"You're checking account balance is $200.00",
"The amounts displayed are wrong.",
"That's not right.",
"It's in the office section.",
"I am ready for what's next.",
"The job inteview is on Wednesday",
"The finanical report that you asked for is in your new reports folder.",
"Payday is on 02/22/2024",
"My check was two hundred",
"The calculations have been accurate until today.",
"Yes, it had been putting out the wrong numbers but it's fixed now.",
"It has been two weeks since I got paid.",
"You are above your current spending limit",
"You have been working a lot recently.",
"I am broke.",
"I'm rich!",
"I have not been entering my transactions on a regular basis.",
"The account forms are in the folder at the top of the page.",
"Your bill was due yesterday."]
# # REQ_YOU = re.compile(r"\b(can|could|will|would|may|might|should|shall|must)\s+you\b", re.I)
# # pattern = r'^\s*\S.*\S?\s*,\s*\S.*\S?\s*$'
# # # pattern = r'\b' + '|'.join(re.escape(word) for word in self.conjunctions + self.prepositions + self.auxilaries + self.pronouns) + r'\b'

# # p=r'^\s*\S.*'

# be_pattern=re.compile(r'\b(am|are|is|was|were|be|been|is\s)')
# import re

# pattern = re.compile(
#     r"\b(?:i'm|you're|we're|that's|it's|am|are|is|was|were|be|been|has\sbeen|had\sbeen|have\sbeen)\b",
#     re.IGNORECASE
# )


# if pattern.search(text):
#     print("found one")


import re

terms = ['be', 'am', 'is', 'are', 'was', 'were', 'been', 'was being', 'is being', 'are being', 'has been', 'had been', 'have been']
# escaped = [re.escape(t.replace(r'\ ', r'\s+') for t in terms]
#  = re.compile(r'\b(?:' + '|'.join(escaped) + r')\b', re.IGNORECASE)
# for phrase in X:
#     m=re.match(pattern, phrase.lower())
#     if m:
#         print("True")



# pattern = r'^\s*\S.*\S?\s*,\s*\S.*\S?\s*$'
alternation_string = "|".join(terms)

# 3. Inject it into your pattern using an f-strin
# We wrap it in non-capturing groups (?:...) to keep the OR logic contained
# pattern = rf'^\s*\S.*\S?\s*(?:\A|\s)(?:{alternation_string})(?:\Z|\s)'
# pattern = rf'^.*(?:\A|\s)(?:{alternation_string})(?:\Z|\s).*'
# for phrase in X:
#     m=re.match(pattern, phrase.lower())
#     if m:
#         print("True")

# p = pattern = r'^\s*\S.*\S?\s*'    # any amount of white space 0 or more times plus tany character that's followed by any character any amount of times.  


# X = [
#     "The requested form is ready for you in the ledger.",
#     "You're checking account balance is $200.00",
#     "The amounts displayed are wrong.",
#     "That's not right."
# ]
# VERB_MATCHER = re.compile(
#     r"\b("
#     r"i'm|you're|we're|they're|it's|that's|"
#     r"am|are|is|was|were|be|been|"
#     r"has\s+been|had\s+been|have\s+been|"
#     r"is\s+being|are\s+being|was\s+being"
#     r")\b",
#     re.IGNORECASE
# )

# INFORMATIVE_BE_PATTERN = re.compile(
#     r"^"                                      # Start of sentence
#     r"(?P<prefix>.*?)"                        # Group 1: Everything before the verb
#     r"\b(?P<verb>"                            # Group 2: Start of the target verb group
#     r"i'm|you're|we're|they're|it's|that's|"   #   - Contractions
#     r"am|are|is|was|were|be|been|"             #   - Simple Be verbs
#     r"has\s+been|had\s+been|have\s+been|"      #   - Perfect forms
#     r"is\s+being|are\s+being|was\s+being"      #   - Progressive forms
#     r")\b"                                    #   - End of verb group
#     r"(?P<suffix>.*)"                         # Group 3: Everything after the verb
#     r"$",                                     # End of sentence
#     re.IGNORECASE
# )

# LINKING_PATTERN = re.compile(
#     r"\b("
#     # The verb block
#     r"seem|seemed|seems|seeming|"
#     r"appear|appeared|appears|appearing|"
#     r"become|became|becomes|becoming|"
#     r"remain|remained|remains|remaining|"
#     r"feel|felt|feels|feeling|"
#     r"look|looked|looks|looking"
#     r")\b"
#     r"(?:\s+(?:like|that|to\s+be))?", # Cleanly eats "like", "that", or "to be" if they follow
#     re.IGNORECASE
# )
# for phrase in links:
#     match = LINKING_PATTERN.match(phrase.strip())
    
#     if match:
#         print(f"✔ Pattern Matched!")
#         # You can instantly pull out the separate components of the structural pattern
#         verb_used = match.group('verb')
#         text_after = match.group('suffix').strip()
        
#         print(f"  Verb Found: [{verb_used}]")
#         print(f"  Data After: [{text_after}]")
#         print("-" * 40)




# for phrase in X:
#     # Find ALL verbs in the sentence
#     matches = list(VERB_MATCHER.finditer(phrase))
    
#     if matches:
#         print(f"✔ Pattern Matched: '{phrase}'")
        
#         # If there are multiple verbs, we look at the last one 
#         # (e.g., in "You're... balance is...", "is" is the primary linking verb)
#         main_match = matches[-1] 
        
#         verb_found = main_match.group(0)
#         start_idx, end_idx = main_match.span()
        
#         # Split the sentence using string slicing based on the verb's position
#         prefix = phrase[:start_idx].strip()
#         suffix = phrase[end_idx:].strip()
        
#         print(f"  Prefix:    [{prefix}]")
#         print(f"  Main Verb: [{verb_found}]")
#         print(f"  Suffix:    [{suffix}]")
#         print("-" * 50)
#     else:
#         print(f"❌ FAILED: '{phrase}'")



# LINKING_PATTERN = re.compile(
#     r"\b("
#     # The verb block
#     r"seem|seemed|seems|seeming|"
#     r"appear|appeared|appears|appearing|"
#     r"become|became|becomes|becoming|"
#     r"remain|remained|remains|remaining|"
#     r"feel|felt|feels|feeling|"
#     r"look|looked|looks|looking"
#     r")\b"
#     r"(?:\s+(?:like|that|to\s+be))?", # Cleanly eats "like", "that", or "to be" if they follow
#     re.IGNORECASE
# )




# import re

# LINKING_PATTERN = re.compile(
#     r"\b("
#     r"seem|seemed|seems|seeming|"
#     r"appear|appeared|appears|appearing|"
#     r"become|became|becomes|becoming|"
#     r"remain|remained|remains|remaining|"
#     r"feel|felt|feels|feeling|"
#     r"look|looked|looks|looking"
#     r")\b"
#     r"(?:\s+(?:like|that|to\s+be|to\s+have))?", # Added "to have" for your 3rd sample
#     re.IGNORECASE
# )

# links = [
#     "It seems like my balances aren't matching up.",
#     "I feel pretty upset about not making my finanical goals this month",
#     "the ledger appears to have some errors in last months entries."
# ]

# for phrase in links:
#     m = LINKING_PATTERN.search(phrase)
#     if m:
#         # Slicing the text around the match
#         start_idx, end_idx = m.span()
#         prefix = phrase[:start_idx].strip()
#         verb_phrase = m.group(0)
#         suffix = phrase[end_idx:].strip()
        
#         print(f"✔ Matched Linking Structure:")
#         print(f"  Prefix: [{prefix}]")
#         print(f"  Verb+:  [{verb_phrase}]")
#         print(f"  Suffix: [{suffix}]")
#         print("-" * 50)

phrase  = ["Your cash account balance is $200.22",
"the report you requested is available in the ledger", "Payday is tomorrow.",
 "The balaances are wrong",
 "The next occurring payday is on 02/22/2026"]
nlp = spacy.load("en_core_web_lg")
for item in phrase:
    doc  = nlp(item)
    for token in doc:
        print(f"{token.text} -- {token.dep_}")

