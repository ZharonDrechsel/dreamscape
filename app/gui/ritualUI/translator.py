# -*- coding: utf-8 -*-
"""
translator.py

Translator — active process layer.
Takes raw Interpreter state and produces a clean, resolved package
ready for Communications to emit without further interpretation.

Two package types:
    'command'       — operational, routed to departments
    'conversational'— social, routed to Communications/response system
"""
import random
from enum import Enum
from . import language_library as lib
import logging


logging.basicConfig(
    filename='dreamscape_comm.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class PackageType(Enum):
    COMMAND        = "command"
    CONVERSATIONAL = "conversational"


class Translator:
    """
    Translates Interpreter state into a clean resolved package.

    Parameters
    ----------
    interpreter : Interpreter
        Fully analyzed Interpreter instance.
        Expected to have run:
            - analyze_transformation()
            - interperet_social_intent()
            - interpret_message()
            - route_command() or route_request() etc.
    """



    adjacency_pairs = {
                    "inquire"   : "answer",
                    "greet"     : "greet",
                    "offer"     : "accept", 
                    "complain"  : "acknowledge",
                    "invite"    : "accept",
                    "request"   : "accept",
                    "inform"    : "acknowledge",
                    "confrim"   : "acknowledge",
                    "ask"       : "answer"
                }

    PROCESS = ["create", "revise", "delete", "navigate",  "retrieve", "analyze", "modify"]

    def __init__(self):
        self.package = {}

    def translate(self, context, system, files):
        """
        Main entry point.
        Determines package type and builds the appropriate package.

        Returns
        -------
        dict : resolved package ready for emit
        """
        print()
        print(f"SOURCE -- {__name__} method --translate")
        print("------------------------------------------")
        print()

        from ...interpreter import StatementObjective  # avoid circular import

        objective = context['objective']
        print(f"Processing message for {objective}")
        
        if objective is StatementObjective.COMMAND:
            print("building command package...")
            self.package = self._build_command_package(context, system, files)
        else:
            self.package = self._build_conversational_package(context, system, files)

        return self.package



    # ─────────────────────────────────────────────────────────────
    #  COMMAND PACKAGE
    #  Operational — routed to departments for execution
    # ─────────────────────────────────────────────────────────────

    def _build_command_package(self, context, system, files):
        """
        Builds a clean command package from resolved semantics.
        Only populated fields travel — empty fields are dropped.
        """
        social = context
        reference   = system

        # extract only populated data fields
        data = self._extract_populated(files)
        print("extracting found data.....")
        print(data)
        print({
            "type":       PackageType.COMMAND.value,
            "department": reference.get("department"),
            "target" : reference.get('target'),
            "request_package": 
                    { f"{reference['command']}_{reference['target']}" : data}
        })
        return {
            "type":       PackageType.COMMAND.value,
            "department": reference.get("department"),
            "target" : reference.get('target'),
            "request_package": 
                    { f"{reference['command']}_{reference['target']}" : data}
        }, social

    # ─────────────────────────────────────────────────────────────
    #  CONVERSATIONAL PACKAGE
    #  Social — routed to Communications for response selection
    # ─────────────────────────────────────────────────────────────

    def _build_conversational_package(self, context, system, files):
        """
        Builds a clean conversational package from social intent,
        objective type, and conversational context resolution.
        """
        print("CONVERSATION PACKAGE")
        print("--------------------")
        print()

        data = self._extract_populated(files)
        
    

        speech_act = context.get("social_act")
        topic  = context.get("topic")
        objective  = context.get("objective")
        intent = context.get("intent")
        knowledge = system.get('mode')

        print(f"EXTRACTED :\nspeech_act -- {speech_act}\ntopic -- {topic}\nobjective -- {objective}")
        print("full social context received --   ", context)

        

        response = self._suggest_response(speech_act, objective)
        
        print()
        print(f"response selected -- {response}")

        transcript = {}

        for k, v in context.items():
            if v:
                transcript[k] = v 
        for x, y in system.items():
            if y:
                transcript[x] = y

        transcript['suggestion'] = response
        transcript['fluency'] = context['fluency']
        if 'command' in transcript:
            transcript.pop('command')
        if 'objective' in transcript:
            transcript.pop('objective')
        
        print(f"Transscript --  {transcript}")

        target = self.translate_discussion(speech_act, **transcript)
        # print("Error --  ", e)
        transcript['target'] = target
        transcript['current_topic'] = f"{response}_{target}_{topic}"
        transcript['response'] = response
        message = self.retrieve_from_catalog(intent, topic, knowledge,  f"{response}_{topic}_{target}")
        return {"type": PackageType.CONVERSATIONAL.value, "message": message}, transcript
    

    def retrieve_from_catalog(self, intent:str, topic:str, knowledge:str, suggestion:str):
        print(f"accessing archive for:\nresponse -- {intent}\ntopic -- {topic}\nsuggestion -- {suggestion} ")
        archive = lib.CONTEXT_MAP.get(intent)
        if  archive:
            print("archive found")
            print(type(archive))
            print(archive)
        else:
            print("Whiy is it not getting the dict?")
            print(type(archive))
        if archive and topic:
            print(f"Found topic {topic} in archive for {intent}")
            check = random.choice(archive[knowledge][suggestion])
            print(check)
            try:
                if check in archive[knowledge]:
                    print(f"found new key {check}")
                    return random.choice(archive[knowledge][check])
            except Exception:
                print("No re-routing foun....")
                return check
            
            return check
            # for key, content in lib.CONTEXT_MAP.items():
            #     for mode, response in content.items():
            #         if check == response:
            #             final_message = random.choice(response[check])
            #         else:
            #             final_message = check
            # print(f"message --   {check}")
            # return final_message
        # print("returning None")
        # return None



    # ─────────────────────────────────────────────────────────────
    #  STRATEGY RESOLUTION
    #  Adjacency pair logic — social_intent + objective → strategy
    # ─────────────────────────────────────────────────────────────

    def _suggest_response(self, intent, objective):
        """
        Resolves response strategy from social intent + objective pair.
        This is the adjacency pair map.
        """
        from ...interpreter import StatementObjective
        print()
        print(f"SOURCE -- {__name__}  method -- _suggest_response")
        print("--------------------------------------------------")
        print(f"(intent -- {intent}, objective -- {objective})")
        if not intent or not objective:
            return "collect"


        pair_map = {
            # request pairs
            ("request", StatementObjective.COMMAND):    "execute",
            ("request", StatementObjective.REQUEST):    "offer",
            ("request", StatementObjective.QUESTION):   "confirm",
            ("request", StatementObjective.STATEMENT):  "provide",

            # inquire / ask pairs
            ("inquire", StatementObjective.QUESTION):   "explain",
            ("inquire", StatementObjective.STATEMENT):  "explain",  
            ("ask",     StatementObjective.QUESTION):   "confirm",
            ("ask",     StatementObjective.STATEMENT):  "acknowledge", # should never happen is a safeguard

            # complain pairs
            ("complain", StatementObjective.STATEMENT): "acknowledge",
            ("complain", StatementObjective.QUESTION):  "explain",
            ("complain", StatementObjective.REQUEST):   "confirm",

            # confirm pairs
            ("confirm", StatementObjective.STATEMENT):  "inform",
            ("confirm", StatementObjective.QUESTION):   "confirm",

            # greet pairs
            ("greet",   StatementObjective.STATEMENT):  "greet",
            ('greet',  StatementObjective.QUESTION) :   "greet",

            # explain / inform pairs
            ("explain", StatementObjective.STATEMENT):  "invite",
            ("inform",  StatementObjective.STATEMENT):  "express",

            # invite pairs
            ("invite",  StatementObjective.REQUEST):    "offer",
            ("invite",  StatementObjective.QUESTION):   "confirm",
            ("invite",  StatementObjective.STATEMENT):  "acknowledge",
        }


            

        strategy = pair_map.get((intent, objective))
        print(f"strategy selected -- {strategy}")
        print(f"if no stategy: {None}")
        return strategy if strategy else "collect"

    # ─────────────────────────────────────────────────────────────
    #  OBJECTIVE SUBTYPE
    #  Preserves modal, system_request, help_request etc.
    # ─────────────────────────────────────────────────────────────
    def translate_discussion(self, speech_act, **kwargs):
        print()
        print(f"SOURCE -- {__name__}  method -- translate_discussion")
        print("-----------------------------------------------------")
        
        x = kwargs.get("target") if 'target' in kwargs else None
        y = kwargs.get("intent")
        s = speech_act
        print("Received transcript for processing:")
        print(kwargs)
        print(x)
        print(y)
        print(s)
        print(type(kwargs['social_act']))
        match kwargs:
            case {"intent": "guidance", "suggestion": "offer", "topic": _, "social_act": _, "fluency": "no_proficiency", "mode": "orientation"}:
                print("Matched Case 1  -- new user intro")
                return 'intro'    
            case {"intent": "information", "topic": _, "suggestion": _, "social_act": "inquire", "fluency":_, "mode":_}:
                return y
            case {"intent": "acknowledgement", "suggestion": "acknowledge", "fluency": _, "social_act": _, "mode": _, "topic": _}:
                return s

            case {"intent" : _, "suggestion": "explain", "topic": _, "fluency":_, "social_act": "inquire", "mode": _ }:
                return kwargs['mode']
            case {"intent": "guidance", "topic": _, "suggestion": "explain", "social_act": "inquire", "fluency": _, "mode": _}:
                return s

            # case ('statement', 'request') | ('question', 'request') | ('statement', 'invite') | ('command', 'inform'):
            #     return 'accept'
            # case ('question', 'confirm') | ('command', 'confirm'):
            #     return 'confirm'
            # case ('statement', 'greet') | ('question', 'greet'):
            #     return 'greet'
            # case ('question', 'inquire'):
            #     return 'answer'
            # case ('command', 'inform'):
            #     pass

        return "support"

    def _resolve_objective_subtype(self, syntax):
        """
        Extracts objective subtype from syntax state.
        Preserves the richer signal from check_interoggative.
        """
        if syntax.get("modal"):
            return "modal"

        speech_act = self.interpreter.speech_act
        if isinstance(speech_act, str):
            return speech_act  # system_request, help_request, choice_request etc.

        return None

    # ─────────────────────────────────────────────────────────────
    #  DATA EXTRACTION
    #  Only populated fields travel — empty lists/dicts dropped
    # ─────────────────────────────────────────────────────────────

    def _extract_populated(self, context: dict):
        """
        Filters context dict to only include populated fields.
        Empty lists, empty dicts, and None values are dropped.
        Syntax and expression working memory is excluded.
        """
        populated = {}

        for key, value in context.items():
            if isinstance(value, list) and len(value) > 0:
                populated[key] = value
        return populated
    
    def inquiry_type(self, intent, context):

        if context[0] in ["how"] and context[1] in ["do", "can"]:
            return "process"
        else:
            return "information"




    # def resolve_subject_matter(self, data:dict):
    #     if not data:
    #         return None
        
    #     subjects = {"transactions"  : {"relevant" : [], "probability" : 0.0},
    #                 "accounts"      : {"relevant" : [], "probability" : 0.0},
    #                 "income"        : {"relevant" : [], "probability" : 0.0},
    #                 "expenses"      : {"relevant" : [], "probability" : 0.0},
    #                 "allocations"   : {"relevant" : [], "probability" : 0.0},
    #                 "income"        : {"relevant" : [], "probability" : 0.0},
    #                 "system"        : {"relevant" : [], "probability" : 0.0}}
        


    #     SEARCHABLE_FIELDS = {
   
    #          "accounts": ["account_name", "account_code", "account_number", "account_type"], 
    #                 "transactions": ["transaction_type", "transaction_number", "transaction_classifier", "description"],
    #                 "income": ["source", "recurrence"],
    #                 "expenses": ["name", "recurrence", "routing", "status"],

    #                 "allocations": ["name", "frequency", "necessity"]}
    #     for terms, values in SEARCHABLE_FIELDS.items():
    #         for w in values:
    #             if w in data.keys():
    #                 subjects[terms]['reference'].extend(data[w])
    #                 subjects[terms]['total'] +=1
    #     print(subjects)
    #     for candidate, votes in subjects.items():
    #         votes['total'] = (votes['total'] / 7) * len(votes['relevance'])

    #     ballet = list(zip([x for x in subjects.keys()], [y['total'] for y in subjects.values()]))
    #     keys = ballet[0]
    #     totals =ballet[1]

    #     winner = max(totals)
    #     topic = keys[totals.index[winner]]


    #     return {"relevant_topic" : topic, "confidence" : winner, "log" : subjects}

pairs_map = { "accept" : ["offer", "acknowledge", "inform", "suggest", "propose", "confirm"],
             "greet"   : ["welcome", "dismiss"],
             "acknowledge" : ["inform", "suggest", "invite", "confirm"],
             "confirm" : ["acknowledge", "inform"],
             "answer"  : ["explain", "provide", "inform", "confirm", "suggest", "offer", "propose"]}
ORIENTATION_PACKAGE = { "orientation" : { "offer_intro" : ["If your stuck or lost I can help guide you through system. Let me familiarlize mmyself with your settings real quick.",
                                                    "I can help you get started! let me check  your system status real quick.",
                                                    "Let me help you get oriented. I'll do a quick status check to see what you need.",
                                                    "That's okay, I can help you get started. Let me do a quick system check to see what your ledger looks like."],
                                        

                                          "offer_transaction_instructions" : ["It doens't look like you have any transactions logged yet, i'f you'd like, show you how to make new entries, edit, delete, and view all your activity."]},
                                        
                        "navigation" :  { "explain_page_navigation" : ["Page navigation can be done throught accessing portals, or entering the room name into the coomm."],
                                          "explain_ledger_navigation" : [],
                                          "explain_system_navigation": []},                                           
                                                            }

GUIDANCE = { "navigation" : { "explain_page_navigation" : ["Page navigation can be done throught accessing portals, or entering the room name into the coomm."],
                              "explain_ledger_navigation" : [],
                              "explain_system_navigation": []}  

}


               # class Translator(QObject):
    
#     library = language_library
#     social_roles = {"inquire": 'answer', 
#                        "invite": 'accepte',
#                        "ask": 'answer',
#                        "inform": "acknowledge",
#                        "request": 'accept',
#                        }
#     def __init__(self, data_stream  = None):
        
#         self.data_stream = data_stream if data_stream else None
#         self.conversation  = None
#         self.user_state = None
#         self.response_role = None

#         self.evaluate_role()

#     def evaluate_role(self):
#         if 'speech_act' not in self.conversation:
#             self.response_role = 'support'
#         elif self.conversation['speech_act'] in self.social_roles:
#             self.response_role = self.social_roles[self.conversation['speech_act']]
#         else:
#             self.response_role = 'support'

#     # def retrive_from_cateloge(self, role: str, topic: str, action:str):
#     #     speech_act = role if  role  in self.social_roles.values() else 'support'
#     #     for key, lib in self.library.CONTEXT_MAP:
#     #         if action == key:
#     #             message = self.search_cateloge(role, action)
#     #             return message
#     def translate_discussion(self):
#         self.evaluate_role()
#         if 'proficiency' in self.conversation and self.conversation['proficiency'] == 'no proficiency':
#             message = self.retrieve_from_catalog(self.response_role, self.conversation['topic'], self.conversation['action'], 'no proficiency')


        
#     def retrieve_from_catalog(self, role, topic):
#         import random
#         role = role if role in self.social_roles.values() else "support"
#         archive = self.library.CONTEXT_MAP.get(role)
#         if archive and topic in archive:
#             return random.choice(archive[topic])

#         return None

#     # def search_catalog(self, role, topic):
#     #     archive = self.library.CONTEXT_MAP.get(role)
#     #     return archive.get(topic) if archive else None

#     def check_conext(self):
#         conditions = {"transactions"}

#     def classify(self, word):
#         goal = True
#         value='hello'
#         role = word

#         match word:
#             case 'inquire':
#                 if goal and not value and role:
#                     pass
#             case 'ask':
#                 pass
#             case 'request':
#                 pass
#             case 'invite':
#                 pass

#     def adapt_cataloge(self):
#         pass

    
#     class Semantics:
#         def __init__(self):
#             pass



# # Python

# # Import necessary libraries
# import nltk
# from transformers import pipeline

# # Initialize NLTK tokenizer (for preprocessing)
# nltk.download('punkt')
# from nltk.tokenize import word_tokenize

# # Use a transformer-based model for language output
# generator = pipeline('text-generation', model='gpt2')

# # Helper function to preprocess input
# def preprocess_input(user_input):
#     tokens = word_tokenize(user_input)  # Tokenization
#     return " ".join(tokens)

# # Function to generate dynamic output
# def generate_output(processed_input, max_length=100):
#     result = generator(processed_input, max_length=max_length, num_return_sequences=1)
#     return result[0]['generated_text']

# # Dynamic language engine loop
# def run_language_engine():
#     print("Welcome to the Dynamic Python Language Engine! Type 'exit' to quit.")
#     while True:
#         user_input = input("You: ")
#         if user_input.lower() == 'exit':
#             print("Exiting... Goodbye!")
#             break

#         processed_input = preprocess_input(user_input)  # Process input dynamically
#         response = generate_output(processed_input)      # Generate response dynamically
#         print(f"Engine: {response}")

# # Main execution
# if __name__ == "__main__":
#     run_language_engine()+
from PySide6.QtWidgets import QWidget
class ResponseState(QWidget):
    def __init__(self):
        super().__init__()

        current_state = None

    def offer(self):
        subject = None
        action = None
        extra_data = None

        anything = None

        