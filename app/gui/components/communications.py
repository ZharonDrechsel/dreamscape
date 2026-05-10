from PySide6.QtCore import Signal, QObject
from PySide6.QtCore import QTimer

from ...interpreter import Interpreter # type: ignore
from ...interpreter import StatementObjective

from transformers import (
    DistilBertTokenizer,
    DistilBertForSequenceClassification
)

import torch
import logging
import numpy as np


logging.basicConfig(
    filename='dreamscape_comm.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# import ...response  # type: ignore
class Communications(QObject): 

    """
    Communications is a centralized portal for all requests, commandts, and input
    between user and system.  All commiunication traffack moves throught this module
    to be processed and routed.

    The Communications module is a part of the RitualUI NLP Experiment. All components 
    within linguistic in nature and drive the sytem processes. 

    Attributes
    ----------------
    communications_active bool:
        the internal state.
    environment_active (bool): 
        the interaction state.
    communicate (signal):
        main user entry signal.
    display_conttent (signal):
        system display refresh signal.
    confirm (bool): signal
        a boolean confirmation for fast triggers.
    turn (signal):
        current senter of informatino.
    speaker (bool):
        currently represents sending or receiving.
    modal (bool): 
        represents the interoggative state of an interaction.
    is_preferred (bool):
        the preference of a response to any given statement, system or user.
    floor_open (bool):
        the floor shifts depending on if a response is requried.
    user_response (none):
        holds user response objects for memory purposes.
    system_response (none):
        stores system respnses for memory purposes.
    preferred_response (none):
        holds the string of the adjacency pair.
    adjacency_pairs (dict):
        dictionary of interaction - respnose pairs.

    Notes
    -----
    - Some signals are still experimental or under review.
        - floor_open and speaker have similar roles but are under review.
        - environment_active is experimental for interaction enhancement.
    - Obsolete signals are NOT listed in the docstring.

    See Also
    -------

    - interpreter.py : an extension of Communications for synatx parsing and intent determination
    - syntax.py      : integrated wit interpreter, includes spacy import for basic NLP assignments
    - context.py     : system route and context receiver, inheritance design underway

    
    """


    communications_active = False   # The communciations system is operational
    environment_active = False      # The environment is active when the system is expecting user response or a continuing conversation is taking place.

    # ----- Qt Signals-----

    Speaker=Signal(object)          # signal emits for user follow-up?
    communicate = Signal(dict)      # sends the user entry to data stream for processing
    display_content = Signal(str)   # calls to datatream to display content in the text view
    confirm = Signal(bool)          # a boolean signal for modal responses
    directive = Signal(str)         # a signal for fast response triggers based on intent or adjacency pair
    # ----- Linguistic Signals-----

    turn = None                     # turn is the speaker. user turn is wating for user response or input
    modal = False                   # if the qustion is in modal form i.e yes/no
    is_preferred = True             # the response is preferred based on the previous sttement
    

    # ----- adjacency pairs -----


    adjacency_pairs = {
                        "inquire"   : "answer",
                        "greet"     : "greet",
                        "explain"   : "acknowledge", 
                        "complain"  : "acknowledge",
                        "invite"    : "accept",
                        "request"   : "accept",
                        "inform"    : "acknowledge",
                        "confirm"   : "acknowledge",
                        "ask"       : "answer"
                    }


    def __init__(self, data_stream = None):
        """Communications module for NLP intent prediction and system interaction
        
        Parameters
        ---------
        data_stream (none):
            sytem data router or none

        Attributes:
        ---------
        data_stream (class):
            sytem data router and signal hub
        self.utterance *none):
            the text entry
        
            
        Notes
        -----
        - only one instance of communications per system should exist. Multiple instnaces
        could cause conflicts with interpretation events. 
        
        """
        super().__init__()

        self.data_stream = data_stream if data_stream else None
        self.interaction = None
        self.speaker = True
        self.floor_open = True 
        self.follow_up = False

        self.actor = None           # the one interacting, 95% of the time user, for system messaes it's the system could store the interpeter object or just themessage
        self.participant = None     # other members of the interaction (system)
        self.actions = None         # the intent that's either occuring or the process undrerway? discussion?

        self.utterance_logs = []
        self.tracker_id = 0

        MODEL_PATH = "INTENT_MODEL_2"
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = DistilBertTokenizer.from_pretrained(MODEL_PATH)
        self.model = DistilBertForSequenceClassification.from_pretrained(MODEL_PATH)
        print("DEBUG: id2label =", self.model.config.id2label)
        print("DEBUG: label2id =", self.model.config.label2id)

        if self.data_stream:
            self.data_stream.system_request.connect(self.receive_system_message)



    def process_query(self, query):
        """
        Main NLP Pipeline for user entry commands, statements, or requests

        Parameters
        --------
        query (str):
            any string entry 
        
        """
        print(f"SOURCE -- {__name__}  method -- process_query")
        print("--------------------------------------------------")
        print(f"Received userquery -- {query}")
        print()
        
        self.load_utterances()
        if not query or query == "communications active...":
            logging.warning("Received empty query.", exc_info=True)
            self.data_stream.display_message("Sorry, I didn't catch that. Could you please rephrase?")
            return

        if self.environment_active and self.follow_up:
            self.data_stream.relay(query)
            return
        
        interpreter = Interpreter(interaction=query, data_stream=self.data_stream)
        system_ques, social_ques = interpreter.translate(tracker_id= self.tracker_id)
        intent = self.social_perception(query)
        self.actor = interpreter # the one interacting, 95% of the time user, for system messaes it's the system could store the interpeter object or just themessage
        
        
        try:
            objective = interpreter.syntax['objective']
        except KeyError:
            logging.error("Error processing command. Key Error -- 'objective' -- not found in syntax.", exc_info=True)
            self.data_stream.display_message("Sorry, I couldn't understand that, could you repeat your request please?")
            return
        

        self.categlog_input(interpreter, objective, system_ques, social_ques, intent)
        
        if not self.environment_active:
            self.Speaker.emit({"routing" : system_ques, "context" : social_ques, "data" : interpreter.context})
            return
        
        self.interact(interpreter, objective, system_ques, social_ques, intent)


    def interact(self, interaction, objective, references, ques, act, intent):
        
        if self.actor.syntax["objective"] is StatementObjective.COMMAND:
            print("routing command to data stream.....")
            self.preferred_response = self.adjacency_pairs['request']
            self.send_message(references, ques, interaction, floor_open=False)
            return   

        if self.participant.syntax['objective'] is StatementObjective.QUESTION:
            if self.participant.syntax["modal"] and intent == 'confirm':
                self.check_confirmation(interaction.utterance)
                self.environment_active = False
                self.floor_open = True
                return
        elif self.participant['modal']:
            self.send_message(references, ques, interaction, floor_open=False)
            return

        if objective is StatementObjective.STATEMENT:
            if act == "request":
                self.preferred_response = self.adjacency_pairs['request']
                self.send_message(references,  ques, interaction, floor_open= False)
                return
            elif act == "invite":
                self.environment_active = False
                self.send_message(references,  ques, interaction, floor_open= False)
                return

        self.send_message(references, ques,interaction, floor =False)
    
    
    def categlog_input(self,  interaction, objective, system_reference, social_ques, intent):

        try:
            key = next(iter(social_ques))
        except KeyError:
            logging.warning("Can't unlock social ques in the comm.")
            self.data_stream.display_message("I coulnd't understand that, can you please rephrase?")
            return
        
        try:
            routing_key = next(iter(system_reference))
        except KeyError:
            logging.warning("Can't unlock social ques in the comm.")
            self.data_stream.display_message("I coulnd't understand that, can you please rephrase?")
            return        
       
        
        try:
            self.preferred_response = intent['intent']
        except KeyError:
            logging.error("Error determining preferred response.", exc_info=True)
            self.data_stream.display_message("Sorry, I couldn't understand the intent. Could you please rephrase?")
            return
        

        routing_info = system_reference[routing_key]
        social_info = social_ques[key]
        social_ques[key]['social_act'] = intent['intent']

        log = [{"id": self.tracker_id, "text": interaction.utterance, "social": social_info, "reference": routing_info}]
        self.log_interactions(log)
        
        print()
        print(f"SOURCE -- {__name__}  method -- interact")
        print(f"Processing for Objective {objective}")

        # if not self.environment_active:
        #     self.Speaker.emit({"routing" : system_reference, "context" : social_ques, "data" : interaction.context})
        #     return
        
        # if objective is StatementObjective.STATEMENT:
        #     self.preferred_response = self.adjacency_pairs['request']
        #     self.send_message(system_reference,  social_ques, interaction, floor_open= False)
        #     return
        
        # if self.participant.syntax['objective'] is StatementObjective.QUESTION:
        #     if self.participant.syntax["modal"] and intent == 'confirm':
        #         self.check_confirmation(interaction.utterance)
        #         self.environment_active = False
        #         self.floor_open = True
        #         return
        #     elif self.participant['modal']:
        #         self.send_message(system_reference, social_ques, interaction, floor_open=False)
        #         return

        # self.send_message(system_reference, social_ques,interaction, floor =False)

    def send_message(self, system_reference, social_ques,  interaction, floor_open: bool):
        """Sends messages to the data stream for roouting and / or data processing."""
        self.turn = 'system'            # system has the floor
        self.floor_open = floor_open    # seems redundant but it is for clarity and to avoid conflicts with the floor settings in interact method

        if not self.actor:
            logging.error("No actor found for message.", exc_info=True)
            self.data_stream.display_message("Sorry, I couldn't identify the speaker. Please try again.")   
            return

        self.previous_statement = self.actor.utterance
        self.communicate.emit({"routing": system_reference, "context": social_ques, "data": interaction.context})
        



    def check_confirmation(self, reference, phrase:str):
        positive = ['yes', 'yeah', 'okay', 'sure', 'it is', 'yep', 'yes it is', 'confirm', 'confirmed']
        negative = ['no', 'nope', "it's not", "no it's not", "i don't think so", "denied", "false", 'it is not']

        phrase = phrase.lower()

        # Check positive confirmations
        for term in positive:
            if term in phrase:
                self.floor_open = True
                self.confirm.emit(True)
                return

        # Check negative confirmations
        for term in negative:
            if term in phrase:
                self.floor_open = True
                self.confirm.emit(False)
                return
            
        message = f"Sorry, I wasn't able to understand that. Are you confirming yes?"
        dep = reference['department']
        self.data_stream.relay_system_message(dep, message, follow_up=True)
        self.is_preferred = False
        return



    def mediate_turn(self, interaction, floor_open):
        # Case 1: Floor open → user initiates
        if floor_open:
            self.turn = ''
        else:
        # Case 2: Floor closed + system just spoke → user responds
            if self.speaker and (self.turn == 'user'):
                self.turn = 'system'
                self.speaker = False

            if self.speaker and (self.turn == 'system'):
                self.turn = 'user'
                self.speaker = False

            if not self.speaker and (self.turn == 'sytem'):
                self.turn = 'user'
                self.speaker = True
            
            if not self.speaker and (self.turn == 'user'):
                self.turn = 'system'
                self.speaker = True
        # Case 3: Floor closed + system has not spoken → system still needs to speak




    # # def interact(self, interaction):
    # def translate_message(self, interaction):
    #     if not interaction.speech_act:
    #         logging.info("No speech act identified, defaulting to 'statement'.", exc_info=True)
    #         interaction.speech_act = 'statement'

    #     parts = interaction.syntax_analyzer.get_parts(interaction.utterance)
    #     extract = context.conversational_context(phrase= interaction.utterance, sentence_parts= parts, info=interaction.context, utterance_id=1)
    #     self.Speaker.emit(extract)
        
        
        


    # def interact(self, interaction, social_ques, system_reference):
    #     if not self.environment_active:
    #         self.send_message(social_ques, system_reference, interaction, floor_open=False)
    #         return
    #     if not self.participant:
    #         self.send_message(social_ques, system_reference, interaction floor_open=False)

    #     if self.participant.syntax['objective'] is StatementObjective.QUESTION:
    #         if self.participant.syntax["modal"]:
    #             self.check_confirmation(interaction.utterance)
    #             return

    #     if self.environment_active:      
    #         self.send_message(interaction, floor_open=False)
    #         return
    #     else:
    #         print("finally emitting........")
    #         self.send_message(social_ques, system_reference, interaction, floor_open=self.floor_open)


    def receive_system_message(self, message, follow_up = False, pre_sequence = False):
        """ Handles incoming system messages and response activity. User respnses if they exist
        are populated with system response details. Floor and turn settings are activated"""


 
        system_message = Interpreter(interaction=message, data_stream=self.data_stream)
                
        system_message.analyze_transformation()
        social = self.social_perception(message)
        if follow_up:
            self.participant = system_message
            print(self.participant)
        print(f"Source -- {self}  method -- receive_system_message")
        print()
        print(f"Received system message: {message}")
        print(f"System Objective -- {system_message.syntax['objective'].value if system_message.syntax['objective'] else 'None'}")
        print(f"Respsonse Ques -- follow up: {follow_up}  pre-sequence: {pre_sequence}")
        # -----------------------------------------------------------------

        if system_message.syntax['objective'] is StatementObjective.QUESTION:
            self.environment_active = True
            self.preferred_response = self.adjacency_pairs[social['intent']]


        elif system_message.syntax['objective'] is StatementObjective.REQUEST:
            self.environment_active = True
            self.preferred_response = self.adjacency_pairs[social['intent']]
        

        elif system_message.syntax['objective'] is StatementObjective.STATEMENT:
            self.environment_active = False
            self.preferred_response = self.adjacency_pairs[social['intent']]

        
        if pre_sequence:
            print("pre-sequence activated, setting environment active and floor status to false.")
            self.environment_active = True
            self.floor_open = False
            self.follow_up = True
            self.post_message(message)
            print("attempting to relay message..... ", f"message -- {message}, id - {id(message)}")
            try:
                QTimer.singleShot(6000, lambda: self.relay_pre_sequence(message))
            except Exception as e:
                logging.info(f"Error occurred while attempting to relay message -- {e}", exc_info=True)
                print(f"Error occurred while attempting to relay message -- {e}")
            return

        # self.post_message(message)
        self.data_stream.display_message(message)
        print("printiing final message and setting floor status to true.")
        print(f"environment active -- {self.environment_active}, follow up -- {follow_up}, pre-sequence: {pre_sequence}")
        print(F"floor status receiving -- {self.floor_open}")
        self.floor_open = True
        print(f"floor status returning -- {self.floor_open}")
        print("CHECK SELF --", id(self))
        print("CHECK VALUE: --", self.floor_open, id(self.floor_open))
        return
  
            

    def relay_pre_sequence(self, message):
        self.data_stream.relay(message)
        return
    
    def formulate_message(self, interaction):
        confirmed = self.confirm
        
    def post_message(self, message: str):
            """Add a message to the response window"""

            icons = {
                "success": "✓",
                "warning": "⚠",
                "info": "ℹ",
                "error": "✗"
            }
            
            colors = {
                "success": "#118C4F",
                "warning": "#FFA500", 
                "info": "#4682B4",
                "error": "#DC143C"
            }
            
            self.data_stream.display_message(message)


    def social_perception(self, sentence):
        device = self.device
        tokenizer = self.tokenizer
        model = self.model
        model.to(device)

        result = self.predict(sentence, model, tokenizer, device)
        print(f"\n'{sentence}'")
        print(f"  intent: {result['intent']}  confidence: {result['confidence']:.2f}")
        return result


    def predict(self, text, model, tokenizer, device):
        print(f"Source -- {self} method -- predict")
        print("Evaluating ai modle for ")
        INTENTS = ['request', 'ask', 'inquire', 'inform', 
                'complain', 'greet', 'confirm', 'explain', 'invite']
        INTENTS = ['request', 'ask', 'inquire', 'inform', 'confirm',
        'complain', 'greet',  'explain', 'invite']
        label2id = {label: i for i, label in enumerate(INTENTS)}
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
            'intent':     id2label[pred_id],
            'confidence': float(probs[pred_id]),
            'all_probs':  {id2label[i]: float(p) for i, p in enumerate(probs)}
        }


    
    def log_interactions(self, log, file_path= r'C:\Users\zdrec\projects\fin_app\utterance_log.json'):
        import json
        self.utterance_logs.append(log)
        try:
            with open(file_path, 'w') as file:
                    json.dump(self.utterance_logs, file, indent = 2, default=str )
        except Exception as e:
            print(f"Error saving monthly update flag: {e}")
            logging.error("Could not save monthly update flag", exc_info=True)
        self.tracker_id +=1


    def load_utterances(self, file_path = r'C:\Users\zdrec\projects\fin_app\utterance_log.json'):
        import json
        with open(file_path, 'r') as json_file:
            data = json.load(json_file)
        self.utterance_logs = data
        self.tracker_id = len(self.utterance_logs) + 1

class Sender:
    def __init__(self):

        self.broadcaster = None
        self.message = None
        self.channel = None
        self.context = None


class Receiver:
    def __init__(self):
        self.response_interaction = None


class Routing:
    def __init__(self):

        self.receiver = None  ## should be partner
        self.objective = None  ## this is not pat of the interaction, this is the semantics 
        self.target = None    ## the subject matter, related to either actions or maybe possibly relation
        self.intent = None  # this is an action request
        self.role = None   ## this is the action verb
