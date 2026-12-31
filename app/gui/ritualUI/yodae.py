
from semiotics import yield_dependency_associations as yoda
from syntax import Syntax
import vocabulary as vocab
import depbug_messages as process
from emotional_state import SUBORDINATE_TRANSFORMATIONS
import spacy
import numpy as np
from transformers import (
    DistilBertTokenizer,
    DistilBertForSequenceClassification
)
from evolve import sense_emotional_state as ems
import torch
MODEL_PATH = "INTENT_MODEL_2"
SENTIMENT_MODEL = "sentiment_model"
# device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
# intent_tokenizer = DistilBertTokenizer.from_pretrained(MODEL_PATH)
# sentiment_tokenizer = tokenizer = DistilBertTokenizer.from_pretrained(MODEL_PATH)
# intent_model = DistilBertForSequenceClassification.from_pretrained(MODEL_PATH)
# sentiment_model = DistilBertForSequenceClassification.from_pretrained(SENTIMENT_MODEL)

INTENTS = ['request', 'ask', 'inquire', 'inform', 'confirm',
'complain', 'greet',  'explain', 'invite']
SENTEMENTS = ["positive", "negative"]

parts_of_speech = vocab.PARTS_OF_SPEECH
semantic_package = vocab.TERM_PACKAGE


spectrm = "~~~~~~~~~~1~~~~~~~~~~2~~~~~~~~~~3~~~~~~~~~~4~~~~~~~~~~5~~~~~~~~~~6~~~~~~~~~~7~~~~~~~~~~8~~~~~~~~~~9~~~~~~~~~~10"

CURRENT_STATE = "happiness"

reactions ={"anabolic" : {"connection", "sequential", "coordination"}, 
             "catabolic" : {"opposition", "negation", "conflict", "rejection"}}


modalities = {"anticipation" : {"will", "shall", "is", "will have"}, 
              "expectation" : {"could", "should", "might", "may", "couldn't "},
              "consideration" : {"should have", "could have", "may have", "might have"},
              }


EMOTION_POOL = {"happiness" : [], "sadness" : [], "anger" : [], "surprise" : [], "fear" : [],    "disgust"  : []}

emotional_opposition = {"happiness" : "sadness",
                        "sadness" : "happiness",
                        "anger" : "digusted",
                        "disgusted" : "anger",
                        "afraid" : "surprise",
                        "surprise" : "afraid"}

CONTEXT_ASSOCIATIONS = {"hardship" : {"primary" : "sadness", "residual" : ["anger", "fear", "disgust", "surprise"]},
                        "amusement" : {"primary" : "happiness", "residual" : ["surprise", "fear"]},
                        "anticipation" : {"primary" : "happiness", "residutal" : ["fear", "sadness", "anger", "disgust", "surprise"]},
                        "conflict" : {"primary" : "anger", "residual" : ["surprise", "fear", "disgust", "sadness"]}, 
                        "generousity" : {"primary" : "happiness", "residual" : ["surprise", "sadness"]}}

CONTEXT = {
    "hardship": [
        "broke", "struggling", "struggle", "homeless", "fired", "unemployed", "unemployment", "homoelessness", "struggled", "homeless", "abandoned",
        "late", "unfortunate", "lost", "tribulations", "overwhelmed", "rejected", "rejection", "rejections", "broken","deny", "begger", "begging", 
        "denied", "denial", "disabled", "disability", "disabilities", "dyslexic", "crippled", "cripple", "failed", "failure", "failing", "fail", 
        "injured", "injury", "inuries", "poverty", "jobless", "cheating", "cheated", "cheat", "hard", "hardship", "hardships", "difficulties", "tougled", 
        "troubles", "troubling", "forclosure", "forclose", "forclosed", "constrained", "restrctions", "restricted"],

    "amusement": [
        "lol", "lmao", "amused", "amusing", "funny", "enjoy", "enjoyed", "enjoyment", "enjoying", "music", "movie", "movies", "games", "game", "movie",
        "song", "sing", "singing", "concert", "show", "theatre", "theatrical", "show", "park", "sport", "play", "sports", "playing", "outdoors", 
        "festival", "festivities", "festivals", "joke", "joking", "jokes", "kidding", "tv", "t.v.", "t.v", "television", "hiking", "hike", "bike", 
        "biking", "outdoors", "camping", "camp", "biked", "hiked", "camped", "rafting", "raft", "travel", "traveling", "traveled", "explore",
        "shop", "shopping", "sledding", "played"],


    "anticipation": [
        "anticpate", "expect", "await", "relish", "eager", "wait", "waiting", "waited", "expected", "anticipated", "anticipating", "expecting",
        "awaiting", "eagerness", "eagerly", "expectancy", "outlook", "suspense", "proposition", "desire"],

    "generosity" : ["help", "helped", "helping", "offered", "offer", "gave", "provided", "offered", "offering", "offers", "gift", "given", "forgive", "forgave",
                    "share", "shared", "sharing", "contribute", "contributed", "contributing", "kind", "kindness", "kindly", "charity", "charitable", 
                    "charities", "thoughtful", "thoughtfulness", "generous", "generously", "generosity", "gifts", "gifted", "dontate", "donated", "donation",
                    "donations", "thankful", "thankfulness", "thanks", "selfless", "selflessly", "sympatheticaly", "sympathetic", "appreciated", 
                    "appreciation", "appreciate", "unselfish", "unselfishly", "grateful", "gratefulness", "gratious", "gratiousness", "gratitude"],

    "conflict" : ["misunderstand", "misunderstanding", "misunderstood", "misunderstandment", "disagree", "disagreement", "fallacy", "falsify", "dispute", "argue", 
                    "argmeent", "arguing", "argued", "misinterpret", "misinterpreted", "misinterpretation", "disagreed", "err9r", "mistake", "mistook",
                    "misaligned", "strife", "fight", "fought", "fighting", "angry", "anger", "failed", "failure", "failing", "quarral", "struggle", 
                    "struggled", "struggling"]

}
        


INTENT_ASSOCIATIONS = {"invite" : {"happinness": "happiness", "residual": ["surprise", "afraid", "sadness", "disgust"]},
                       "complain" : {"primary": "angry", "residual" : ["sadness", "angry", "surprise", "disgust", "afraid"]},
                       "greet" :   {"primary" : "happiness", "residual" : ["surprise"]},
                       "confirm" : {"primary" : "happiness", "residual" : ["surprise"]},
                       "explain" : {"primary" : "happiness", "residual" : ["sadness", "angry", "disgust", "afraid"],},
                       "inform" : {"primary" : "happiness", "residual" : ["surprise", "digust", "afraid", "angry", "sadness"]},
                       "command" : {"primary" : "happiness", "residual" : ["angry", "afraid", "disgust", "surprise"]},
                       "request" : {"primary" : "happiness", "residual" : ["sadness", "surprise", "angry", "afraid", "disgust"]},
                       "inquire" : {"primary" : "happiness", "residual" : ["surprise", "sadness", "angry", "disgust", "afraid"]},
                       "ask" :  {"primary" : "happiness", "residual"  : ["surprise", "sadness", "angry", "disgust"]}}

ANTICIPATION = ["happiness", "fear"]

ILLUCIONARY_MAPPING = {"invite" : "anticpation"}

samples = ["He was super emotional during that show. I've never seen such an incredibly powerful performance in my life, and I've been to a lot of concerts."]

signified = []
# cycle = []
# semiotic_fission = []



def predict(classifier:str, text:str, labels:list, model, tokenizer, device):
    print(f"Source --  method -- predict")
    print("Evaluating ai modle for ")
    
    
    label2id = {label: i for i, label in enumerate(labels)}
    id2label = {i: label for label, i in label2id.items()}    
    MAX_LEN      = 128
    model.eval()
    encoding = tokenizer(
        text,
        truncation=True,
        padding=True,
        max_length=MAX_LEN,
        return_tensors='pt'
    ).to(device)

    with torch.no_grad():
        outputs = model(**encoding)
        probs   = torch.softmax(outputs.logits, dim=1).cpu().numpy()[0]
        pred_id = np.argmax(probs)

    return {
        classifier:     id2label[pred_id],
        'confidence': float(probs[pred_id]),
        'all_probs':  {id2label[i]: float(p) for i, p in enumerate(probs)}
    }


def social_perception(aspect:str, sentence:str, keys:list):
    device =  torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = None
    tokenizer = None
    intent_tokenizer = DistilBertTokenizer.from_pretrained(MODEL_PATH)
    sentiment_tokenizer = tokenizer = DistilBertTokenizer.from_pretrained(MODEL_PATH)
    intent_model = DistilBertForSequenceClassification.from_pretrained(MODEL_PATH)
    sentiment_model = DistilBertForSequenceClassification.from_pretrained(SENTIMENT_MODEL)

    if aspect == "illucionary_act":
        model = intent_model
        tokenizer = intent_tokenizer
    elif aspect == "sentiment":
        model = sentiment_model
        tokenizer = sentiment_tokenizer

    if not model or not tokenizer:
        return
    
    if model:
        model.to(device)

    result = predict(aspect, sentence, keys, model, tokenizer, device)
    print(f"\n'{sentence}'")
    print(f"  {aspect}: {result[aspect]}  confidence: {result['confidence']:.2f}")
    return result




def electron_spit(stage = "expression", **kwargs):
    inner_k = None
    outer_k = None
    proton = None
    findings = []
    observation = kwargs
    print(f"observations received -- {observation}")
    print(f"stage currenly processing : {stage}")
    protons  = observation[stage].split() if observation[stage] else None
    print(f"Checking protons for stage {stage} and protons {protons}")
    if not protons:
        return outer_k, inner_k, proton

    for proton in protons:
        matches = [
            (outer_key, inner_key, item)
            for outer_key, inner_dict in SUBORDINATE_TRANSFORMATIONS.items()
            for inner_key, item_list in inner_dict.items()
            for item in item_list
            if item == proton.lower()
        ]

        print(f"findings : {matches}")

    return matches
        # return outer_k, inner_k, proton


def associate(stage = "expression", **kwargs):
    inner_k = None
    outer_k = None
    proton = None
    findings = []
    observation = kwargs
    print(f"observations received -- {observation}")
    protons  = observation[stage].strip().lower().split() if observation[stage] else None
    if not protons:
        return outer_k, inner_k, proton
  

    for proton in protons:
        matches = [
            (association, item)
            for association, item_list in CONTEXT.items()
            for item in item_list
            if item == proton.lower()
        ]

        print(
            f"result found : proton -- {matches}"
        )
    # if matches:
    #     for match in matches:
    #         if match[0] in 
    return matches


# def validate_complaint(primaries:list, residuals:list):



# sample_text = "This damn file won't open I keep trying over and over again and it fails every time!"
# sample_text = "I can't even get this stupid system to work right "
# process.build_process_header(text="NLP sentence parser: Extraction")
# analyzer = Syntax(sample_text, parts_of_speech=parts_of_speech, semantic_package=semantic_package)
# process.start_phase(text="not needed", phase = analyzer._seperate_clauses)

# _nlp = analyzer._nlp
# obitals = analyzer._seperate_clauses(sample_text)

# waves = []
# weights = []

# for text in obitals:
#     text_doc = _nlp(text)
#     cycle, semiotic_fission = yoda(text_doc, cycle, semiotic_fission)
#     print(cycle)

    
# waves = []

# weights = []
# protons = []
# neutrons = []
# primary_signified = [{"happiness" : "neutral"}]
# residual_signified = []
# electromagnetic_charge = []
# ions = []
# electrons = []
# semiotic_fission  = [x for x in semiotic_fission if x]
# print(f"pre processed semiotic fission:  {semiotic_fission}")



            


# sentiment = social_perception('sentiment', sample_text, SENTEMENTS)

# print(f"identified sentiment:  {sentiment["sentiment"]}")
# illucion = social_perception('illucionary_act', sample_text, INTENTS)
# intent = illucion["illucionary_act"]
# pool = INTENT_ASSOCIATIONS[intent]
# primary_signified.append({pool["primary"] : intent})
# for res in pool["residual"]:
#     residual_signified.append({res : intent})

def build_context(semiotic_fission:list, intent:str, primary_signified:list, residual_signified:list, ions:list, electromagnetic_charge:list, waves:list):
    for nuclei in semiotic_fission:  
        for index, event in enumerate(nuclei, start = 1):
            electrons = []
            
            if "signifier" in event:
                print(f"signifier found\n{event["signifier"]}")

                electrons = event["signifier"].split()
                print(f"evaluating electrons:  {electrons}")
                if electrons and any(e.lower() in ["am", "i'm", 'im'] for e in electrons):
                    print(f"evaluatinog for pronoun")
                    matched = electron_spit(stage = "signifier", **event)
                    for pair in matched:
                        outer = None
                        print(f"returned mathces : {matched}")
                        if pair and pair[0] and pair[2]:
                            outer = pair[0]
                            if "not" in electrons:
                                outer = emotional_opposition[pair[0]]
                        if event["system"] == "root":
                            if outer:
                                primary_signified.insert(0, {outer : event["expression"]})
                            if residual_signified:
                                indicator = None
                                for i, assumption in enumerate(residual_signified):
                                    state =  next(iter(assumption))
                                    if state: 
                                        indicator = assumption[state]
                                    if state and outer and state == outer:
                                        if indicator and intent and indicator == intent:
                                            ripple = residual_signified.pop(i)
                                            primary_signified.insert(1, ripple)
                                for i, assumption in enumerate(primary_signified):
                                    state =  next(iter(assumption))
                                    if state:
                                        if indicator and assumption[state] == indicator: 
                                            ripple = primary_signified.pop(i)
                                            residual_signified.append(ripple)
                        else:
                            if outer:
                                residual_signified.append({outer : event["expression"]})
                        if outer:
                            waves.append(event)
                            ions.append(pair)
                    matched = electron_spit(**event)
                    for pair in matched:
                        outer = None
                        print(f"returned mathces : {matched}")
                        if  pair and pair[0] and pair[2]:
                            
                            outer = pair[0]
                            if "not" in electrons:
                                outer = emotional_opposition[pair[0]]
                        if event["system"] == "root":
                            if outer:
                                primary_signified.append({outer : event["expression"]})
                            if residual_signified:
                                indicator = None
                                for i, assumption in enumerate(residual_signified):
                                    state =  next(iter(assumption))
                                    if state: 
                                        indicator = assumption[state]
                                    if state and state == outer:
                                        if indicator and intent and indicator == intent:
                                            ripple = residual_signified.pop(i)
                                            primary_signified.insert(1, ripple)
                                for i, assumption in enumerate(primary_signified):
                                    state = next(iter(assumption))
                                    if state:
                                        if indicator and assumption[state] == indicator: 
                                            ripple = primary_signified.pop(i)
                                            residual_signified.append(ripple)
                        else:
                            if outer:
                                residual_signified.append({outer : event["expression"]})
                        
                        if outer:
                            waves.append(event)
                            ions.append(pair)     
                electromagnetic_charge.append((electrons[0], electrons[1] if len(electrons) >  1 else event["expression"].split()[0]))

    
                


    for nuclei in semiotic_fission:
        for event in nuclei:
            if "signifier" in event:
                print(f"signifier found\n{event["signifier"]}")
                electrons = event["signifier"].split()
                if electrons and any(e.lower() not in ["am", 'im', "i'm"] for e in electrons):
                    matched = electron_spit(stage = "signifier", **event)

                    if intent == "complain" and ((event["subject_charge"] and event["subject_charge"].lower() == "why") or (event["verb_charge"] and event ["verb_charge"].lower() == "why")):
                        if residual_signified:
                            for i, assumption in enumerate(residual_signified):
                                state =  next(iter(assumption))
                                if state:
                                    if assumption[state] == intent:
                                        caustic = residual_signified.pop(i)
                                        primary_signified.append(caustic)
                            for i, assumption in enumerate(primary_signified):
                                state =  next(iter(assumption))
                                if state:
                                    if assumption[state] == "neutral":
                                        caustic = primary_signified.pop(i)
                                        primary_signified.append(caustic)
                            for i, assumption in enumerate(primary_signified):
                                    state =  next(iter(assumption))
                                    if state == 'happiness' and assumption[state] == intent:
                                        caustic = primary_signified.pop(i)
                                        residual_signified.append(caustic)
                    for pair in matched:
                        print(f"returned mathces : {matched}")

                        outer = None
                    
                        if pair and pair[0] and pair[2]:
                            outer = pair[0]
                            if "not" in electrons:
                                outer = emotional_opposition[outer]
                        if event["system"] == "root":
                            if outer:
                                primary_signified.append({pair[0] : event["expression"]})
                        else:
                            if outer:
                                residual_signified.append({pair[0] : event["expression"]})
                        if outer:
                            waves.append(event)
                            ions.append(pair)
                    matched = electron_spit(**event)

                    for pair in matched:
                        print(f"returned mathces : {matched}")
                        outer = None
                        if pair and pair[0] and pair[2]:
                            outer = pair[0]
                            if "not" in electrons:
                                outer = emotional_opposition[outer]
                        if event["system"] == "root":
                            if outer:
                                primary_signified.append({pair[0] : event["expression"]})
                        else:
                            if outer:
                                residual_signified.append({pair[0] : event["expression"]})
                        if outer:
                            waves.append(event)
                            ions.append(pair)     
                # electromagnetic_charge.append((electrons[0], electrons[1] if len(electrons) > 1 else event["expression"].split()[0]))




    for nuclei in semiotic_fission:
        for event in nuclei:
            if "signifier" in event:
                print(f"signifier found for context\n{event["signifier"]}")
                electrons = event["signifier"].split()
                print(f"evaluating context telectrons:  {electrons}")
                # if electrons and any(e.lower() in ["am", "i'm", 'im'] for e in electrons):
                print(f"evaluatinog for pronoun")
                matched = associate(stage = "signifier", **event)
                print(f"matched context:  {matched}")
                for pair in matched:
                    inner = None
                    outer = None
                    associated = []
                    print(f"returned mathces : {matched}")
                    if pair and pair[0] and pair[1]:
                        inner = pair[0]
                    if inner and inner in CONTEXT_ASSOCIATIONS:
                        outer = CONTEXT_ASSOCIATIONS[inner]["primary"]
                        print(f"set inner and outer : inner:  {inner}, outer : {outer}")
                    if outer:
                        if "not" in electrons:
                            outer = emotional_opposition[outer]
                        for family in CONTEXT_ASSOCIATIONS[inner]["residual"]:
                            residual_signified.append({family : event['expression']})
                        primary_signified.insert(1, {outer : event["expression"]})
                        waves.append(event)
                        ions.append((outer, pair[0], pair[1]))
                matched = associate(**event)
                print(f"checked context")
                print(f"matched context:  {matched}")
                for pair in matched:
                    inner = None
                    outer = None
                    associated = []
                    print(f"returned mathces : {matched}")
                    if pair and pair[0] and pair[1]:
                        inner = pair[0]
                    if inner and inner in CONTEXT_ASSOCIATIONS:
                        outer = CONTEXT_ASSOCIATIONS[inner]["primary"]
                        print(f"set inner and outer : inner:  {inner}, outer : {outer}")
                    if outer:
                        if "not" in electrons:
                            outer = emotional_opposition[outer]
                        for family in CONTEXT_ASSOCIATIONS[inner]["residual"]:
                            residual_signified.insert(1, {family : event['expression']})
                        primary_signified.append({outer : event["expression"]})
                        waves.append(event)
                        ions.append((outer, pair[0], pair[1]))


    # for nuclei in semiotic_fission:
    #     for sigified in primary_signified:
    #         for event in nuclei:
                
        for nuclei in semiotic_fission:
            print("entering the charge selecton")
            for event in nuclei:
                for key in event:
                    if key not in ["signifier", "expression", "bond", "root_bond", "relational_link"]:
                        print(
            f"checking detail information\n"
            f"signifier: {event['signifier']}\n"
            f"key: {key}\n"
            f"value: {event[key]}"
        )
                    if event[key]:
                        print(f"processing electrons for value {key}")
                        electrons = event[key].split()
                        print(f"evaluating context telectrons:  {electrons}")
                        # if electrons and any(e.lower() in ["am", "i'm", 'im'] for e in electrons):")
                        matched = electron_spit(stage = key, **event)
                        print(f"matched context:  {matched}")
                        for pair in matched:
                            outer = None
                            print(f"returned mathces : {matched}")
                            if pair and pair[0] and pair[2]:
                                outer = pair[0]
                                if "not" in electrons:
                                    outer = emotional_opposition[pair[0]]
                            if event["system"] == "root":
                                if outer:
                                    primary_signified.append({outer : event[key]})
                                if residual_signified:
                                    indicator = None
                                    for i, assumption in enumerate(residual_signified):
                                        state = next(iter(assumption))
                                        if state: 
                                            indicator = assumption[state]
                                        if state and outer and state == outer:
                                            if indicator and intent and indicator == intent:
                                                ripple = residual_signified.pop(i)
                                                primary_signified.insert(1, ripple)
                                    for i, assumption in enumerate(primary_signified):
                                        state =  next(iter(assumption))
                                        if state:
                                            if indicator and assumption[state] == indicator: 
                                                ripple = primary_signified.pop(i)
                                                residual_signified.append(ripple)
                            else:
                                if outer:
                                    residual_signified.append({outer : event[key]})
                            if outer:
                                waves.append(event)
                                ions.append(pair)
    node = None
    catabolic_node = None

    for nuclei in semiotic_fission:
        interference = None
        for event in nuclei:
            if "signifier" in event:
                print(f"signifier found\n{event["signifier"]}")
                electrons = event["signifier"].split()
                # if electrons and any(e.lower() in ["was"] for e in electrons):
                matched = electron_spit(**event)
                for pair in matched:
                    print(f"returned mathces : {matched}")
                    outer = None
                    if pair and pair[0] and pair[2]:
                        node = event["root_bond"] if event["root_bond"] and event["root_bond"].lower() == 'but' else None
                        catabolic_node = event["root_bond"] if event["root_bond"] and event["root_bond"].lower() == 'and' else None
                        print(f"catabolic node:  {catabolic_node}")
                        outer = pair[0]
                        if "not" in electrons:
                            outer = emotional_opposition[outer]
                    if outer:
                        residual_signified.append({pair[0] : event["expression"]})

                    if outer:
                        waves.append(event)
                        ions.append(pair)
                
        print(f"node found:  {node}")
        for event in nuclei:
            caustics = None
            secondary = None
            state = None
            expressed = None
            conditional = None
            if event["root_bond"] and node and event["root_bond"] == node:
                if primary_signified:
                    for i, assumption in enumerate(primary_signified):
                        state =  next(iter(assumption))
                        if state:
                            expressed = assumption[state]
                        if expressed and event["expression"] == expressed:
                            caustics = primary_signified.pop(i)
                if residual_signified:
                    for i, assumption in enumerate(residual_signified):
                        state =  next(iter(assumption))
                        if state:
                            expressed = assumption[state]
                        if expressed and event["expression"] == expressed:
                            secondary = residual_signified.pop(i)
            if event["root_bond"] and catabolic_node and event["root_bond"] == catabolic_node:
                print(f"found match for catbolic reaciont -- {event["signifier"]}")
                if primary_signified:
                    print("checking primary")
                    for i, assumption in enumerate(residual_signified):
                        state =  next(iter(assumption))
                        if state:
                            expressed = assumption[state]    
                    print(f"expressed state from primary : -- {expressed}")     
                    if residual_signified:
                        print("checking the reisiduals")
                        for i, item in enumerate(residual_signified):
                            state =  next(iter(assumption))
                            print(f"item : {item} -- item value:  {item[state] if state in item else "didnt find a key"}")
                            print(f"expessed and residual state -- {expressed} : {item[state] if state in item else "didn't find key"}")
                            if expressed and state in item and expressed == item[state]:
                                addition = residual_signified.pop(i)
                                primary_signified.append(addition)      
            if primary_signified:
                for i, assumption in enumerate(primary_signified):
                    print(f"found assumption: {assumption}")
                    state =  next(iter(assumption))
                    if state:
                        expressed = assumption[state]
                    if expressed and event["expression"] and expressed in event["expression"]:
                        conditional = event["relation"]
                    if conditional and conditional in vocab.PARTS_OF_SPEECH["subordinates"]:
                        condition = primary_signified.pop(i)
                        primary_signified.append(condition)

            if caustics:
                residual_signified.append(caustics)
            if secondary:
                primary_signified.append(secondary)

    return primary_signified, residual_signified, ions, electromagnetic_charge, waves


for sample_text in samples:
    cycle = []
    semiotic_fission = []    

    protons = []
    neutrons = []
    primary_signified = [{"happiness" : "neutral"}]
    residual_signified = []
    electromagnetic_charge = []
    ions = []
    electrons = []       
    neutrons = []
    primary_signified = [{"happiness" : "neutral"}]
    residual_signified = []
    electromagnetic_charge = []
    ions = []
    electrons = []
    waves = []

    analyzer = Syntax(sample_text, parts_of_speech=parts_of_speech, semantic_package=semantic_package)
    process.start_phase(text="not needed", phase = analyzer._seperate_clauses)
    illucion = social_perception('illucionary_act', sample_text, INTENTS)
    intent = illucion["illucionary_act"]
    pool = INTENT_ASSOCIATIONS[intent]
    primary_signified.append({pool["primary"] : intent})
    obitals = analyzer._seperate_clauses(sample_text)

    _nlp = analyzer._nlp
    for text in obitals:


        text_doc = _nlp(text)
        cycle, semiotic_fission = yoda(text_doc, cycle, semiotic_fission)
        semiotic_fission  = [x for x in semiotic_fission if x]
        print(cycle)

        for res in pool["residual"]:
            residual_signified.append({res : intent})

        primary_signified, residual_signified, ions, electromagnetic_charge, waves = build_context(semiotic_fission, 
                                                                                                   intent, 
                                                                                                   primary_signified, 
                                                                                                   residual_signified, 
                                                                                                   ions, 
                                                                                                   electromagnetic_charge, 
                                                                                                   waves)
        # emotional_state = ems(sample_text, electromagnetic_charge, primary_signified, residual_signified, ions, intent) 
        # print(emotional_state)
        # print()
        print(cycle)
        print(f"Signified emotions: {primary_signified}")
        print(f"redidual emotioos {residual_signified}")
        print(f"electormagnetics : {electromagnetic_charge}")
        print(f"ions : {ions}")
        print()
        print(waves)
        print()


# for text in obitals:
#     text_doc = _nlp(text)
#     cycle, semiotic_fission = yoda(text_doc, cycle, semiotic_fission)
#     print(cycle)

# emotional_state = ems(sample_text, electromagnetic_charge, primary_signified, residual_signified, ions, intent )    

# print(cycle)
# print(f"Signified emotions: {primary_signified}")
# print(f"redidual emotioos {residual_signified}")
# print(f"electormagnetics : {electromagnetic_charge}")
# print(f"ions : {ions}")
# print()
# print(waves)
# print()

# print(emotional_state)