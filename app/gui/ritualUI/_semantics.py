from . import vocabulary as vocab
from datetime import datetime

def normalize(tokens:list):
    normalized = []

    for word in tokens:
        term = word.strip('?.,!')
        tri = {term[i:i+3] for i in range(len(term)-2)}
        bi = {term[i:i+2] for i in range(len(term)-1)}

        normalized_word = None

        # TRIGRAMS
        for key, grams_list in vocab.TRIGRAMS.items():
            vocab_grams = set(grams_list)
            matches = len(tri & vocab_grams)
            score = matches / len(grams_list)

            if score >= 0.55:
                normalized_word = key
                break

        # ACTIONS (bigrams)
        if normalized_word is None:
            for act, bi_gram in vocab.ACTIONS.items():
                vocab_grams = set(bi_gram)
                matches = len(bi & vocab_grams)
                score = matches / len(bi_gram)

                if score >= 0.75:
                    normalized_word = act
                    break

        # If nothing matched, keep original
        if normalized_word is None:
            normalized.append(word)
        else:
            normalized.append(normalized_word)
    return normalized


def check_for_date(word):
    date_formats = ['%Y-%m-%d',
                    '%m/%d/%Y',
                    '%B %d',
                    '%b %d',
                    '%m/%d/%y',
                    '%m-%d-%Y'
                    ]

    for fmt in date_formats:
        try:
            datetime.strptime(word, fmt)
            return True
        except ValueError:
            print("no date item found")
    return False



def verify_numeric(token):
        try:
            float(token)
            return True
        except ValueError:
            return False
            



def process_vestigial_context(syntax:dict,  semantics:dict, context:dict):
    processed = []
    unprocessed = []

    if syntax['parts']:
        parts = syntax["parts"]
        for term in parts:
            if term == semantics["target"] or term == semantics["receiver"]:
                processed.append(term)
            for values in context.values():
                if term in values and term not in processed:
                    processed.append(term)
            if term not in processed:
                unprocessed.append(term)

    context['context'] = unprocessed
    return context



def resolve_topic(system, access, context) -> str:
    # 1. target from routing
    topic = system[access].get('target')
    if topic:
        return topic
    
    # 2. dependency parsing fallback
    SKIP_PRONOUNS = {"i", "my", "our", "your", "you", "mine"}
    if "dependencies" in context:
        for k, v in context["dependencies"].items():
            k_str = str(k).lower()
            if str(v) == "nsubj" and not k_str.isdigit() and k_str not in SKIP_PRONOUNS:
                return str(k)
            if str(v) == "dobj":
                return str(k)
    return None



def resolve_intent(pos, inflections, req_starters:dict) -> str:

    # 2. ROOT token
    for item in pos:
        if item[1] == "ROOT":
            return item[0]
    
    # 3. first verb that isn't a request starter
    for term, tag in inflections.items():
        if tag[1] in ['VB', 'VBP'] and (tag[0] not in v for v in req_starters.values()):
            return term
    
    return None


#  - the department
#  - all of the department knowledge
#  - deparmtent rules and concepts
#  - what the user is trying to do
#  - etc

verb = None
noun_phrase = None
additional_info = None
objective = None
command_package = f"The user is making a{'n ' + objective  if objective == 'exclimation' else objective} to {verb} {noun_phrase} {additional_info if additional_info else ''}"