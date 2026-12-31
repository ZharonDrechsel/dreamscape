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
    level=logging.DEBUG,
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

    Speaker=Signal(dict)          # signal emits for user follow-up?
    communicate = Signal(dict)      # sends the user entry to data stream for processing
    display_content = Signal(str)   # calls to datatream to display content in the text view
    # confirm = Signal(bool)          # a boolean signal for modal responses
    directive = Signal(str)         # a signal for fast response triggers based on intent or adjacency pair
    # ----- Linguistic Signals-----

    turn = None                     # turn is the speaker. user turn is wating for user response or input
    modal = False                   # if the qustion is in modal form i.e yes/no
    is_preferred = True             # the response is preferred based on the previous sttement
    

    # ----- adjacency pairs -----


    adjacency_pairs = {
                        "inquire"   : "inform",
                        "greet"     : "greet",
                        "explain"   : "acknowledge", 
                        "complain"  : "acknowledge",
                        "invite"    : "accept",
                        "request"   : "accept",
                        "inform"    : "acknowledge",
                        "confirm"   : "acknowledge",
                        "ask"       : "confirm"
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
        self.actor = None           # the one interacting, 95% of the time user, for system messaes it's the system could store the interpeter object or just themessage
        self.participant = None     # other members of the interaction (system)
        
        self.floor_open = True 
        self.follow_up = False
        self.preferred_response = None
        self.actions = None         # the intent that's either occuring or the process undrerway? discussion?
        self.conversation_active= False

        self.utterance_logs = self.load_utterances()
        self.tracker_id = 0

        MODEL_PATH = "INTENT_MODEL_2"
        SENTIMENT_MODEL = "sentiment_model"
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.intent_tokenizer = DistilBertTokenizer.from_pretrained(MODEL_PATH)
        self.sentiment_tokenizer = self.tokenizer = DistilBertTokenizer.from_pretrained(MODEL_PATH)
        self.intent_model = DistilBertForSequenceClassification.from_pretrained(MODEL_PATH)
        self.sentiment_model = DistilBertForSequenceClassification.from_pretrained(SENTIMENT_MODEL)

        self.INTENTS = ['request', 'ask', 'inquire', 'inform', 'confirm',
        'complain', 'greet',  'explain', 'invite']
        self.SENTEMENTS = ["positive", "negative"]

        if self.data_stream:
            self.data_stream.system_request.connect(self.receive_system_message)

        self.confirmed = False


    def _listen(self, message:str):
        print(f"SOURCE -- {__name__}  method -- process_query")
        print("--------------------------------------------------")
        print(f"Interpreting User Input --- {message}")
        print()
        
        print(f"Current floor status -- {self.floor_open}")
        print(F"current environment -- {self.environment_active}")
        print(f"Preferred Response -- {self.preferred_response if self.preferred_response else "No response"}")
        print()


        self.load_utterances()
        if not message or message == "communications active...":
            logging.debug("Received empty query.", exc_info=True)
            self.data_stream.display_message("Sorry, I didn't catch that. Could you please rephrase?")
            return

        interpreter = Interpreter(interaction=message, data_stream=self.data_stream)
        illocution = self.social_perception('illucionary_act', message, self.INTENTS)
        system_ques, social_ques, emotional_state = interpreter.translate(tracker_id = self.tracker_id)
        interpreter, social_ques, illocution, objective = self.extend_social_context(interpreter, illocution, social_ques)
        self.categlog_input(interpreter, objective, system_ques, social_ques, illocution, emotional_state)
       
        if interpreter.syntax["objective"] is StatementObjective.COMMAND:
            print("routing command to data stream.....")
            self.preferred_response = self.adjacency_pairs['request']
            self.send_message(system_ques, social_ques, interpreter, floor_open=False)
            return
        
        if not self.environment_active:
            print("Initiating interaction.....")
            self.send_message(system_ques, social_ques,  interpreter, floor_open=False)
            return
        

      
        self.interact(message, interpreter, system_ques, social_ques, illocution)

    def extend_social_context(self, interpreter, illocution, social_ques):

        if len(interpreter.context["context"]) < 2 and illocution['confidence'] < 0.75 and illocution['illucionary_act'] == 'request':
            illocution['illucionary_act'] = 'inform'

        
        try:
            objective = interpreter.syntax['objective']
        except KeyError:
            logging.error("Error processing command. Key Error -- 'objective' -- not found in syntax.", exc_info=True)
            self.data_stream.display_message("Sorry, I couldn't understand the phrasing, can reepat that?")
            return
        
        try:
            key = next(iter(social_ques))
        except KeyError:
            logging.error("Error accessing social dict. Key Error -- 'utterance id' -- not found in social ques.", exc_info=True)
            self.data_stream.display_message("Sorry, I don't understand what you're looking for.")
            return
        
        act = illocution['illucionary_act']
        if len(interpreter.context["context"]) < 2 and illocution['confidence'] < 0.75:
            illocution['illucionary_act'] = 'inform'
            interpreter.syntax['objective'] = StatementObjective.STATEMENT
        else:
            illocution['illucionary_act'] == act
            interpreter.syntax['objective'] = interpreter.syntax['objective']
        
        social_ques[key]['illucionary_act'] = illocution['illucionary_act']
        social_ques[key]['speech_act'] = f"{social_ques[key]['illucionary_act']}_{social_ques[key]['perlocutionary_act']}"
        return interpreter, social_ques, illocution, objective


    
    def interact(self, message, interaction,  system_ques, social_ques, illocution):
        print()

   
        print(f"SOUCE -- {__name__}  method -- interact")
        print(f"Participant objective -- {self.participant.syntax['objective'].value}")
        print(f"illucionary act -- {illocution['illucionary_act']}")    
        print(f"follow_up -- {self.follow_up}")    
        print(f"preferred response for interac : {self.preferred_response}")

        def confirm_or_deny():
            print("confirming question .......")
            confirmation = self.social_perception('sentiment', message, self.SENTEMENTS)
            print(f"confirming sentiment -- {confirmation["sentiment"]}")
            print(f"relaying {confirmation['sentiment']}")
            self.data_stream.confirm(confirmation['sentiment'])
            return
            
        if self.participant:
            print(self.participant.syntax['modal'])
            print(self.participant.perlocution)
            print(f"CHECKING ELIF: perlocution={self.participant.perlocution} preferred={self.preferred_response}")
        if self.participant and self.participant.syntax['objective'] is StatementObjective.QUESTION:
            print(self.participant.syntax['modal'])
            print(self.participant.perlocution)
            print("The system is waiting for a repsonse")        
            if self.participant.syntax["modal"] and illocution['illucionary_act'] == 'confirm':
                print(f"the response should be modal -- {self.participant.syntax['modal']}")
                confirm_or_deny()
                return
            elif self.participant.perlocution in ['information', 'acknowledgements','operations', 'modal'] and self.preferred_response in ['inform', 'accept', 'confirm']:
                self.data_stream.relay((self.preferred_response if self.preferred_response else "acknowledge", message))
                return

        
        if self.follow_up and (self.preferred_response in ['inform', 'accept', 'acknowledge', 'confirm']):
            print("Open environrment relay ...")
            print(f"preferred response -- {self.preferred_response}")
            self.data_stream.relay((self.preferred_response if self.preferred_response else "acknowledge", message))
            return
   


        if interaction.syntax["objective"] is StatementObjective.STATEMENT:
            if  self.preferred_response == 'inform':
                self.data_stream.relay((self.preferred_response if self.preferred_response else "acknowledge", message))
            if illocution["illucionary_act"] == "request":
                self.preferred_response = self.adjacency_pairs['request']
                self.send_message(system_ques,  social_ques, interaction, floor_open= True)
                return
            elif illocution["illucionary_act"]  == "invite":
                self.environment_active = False
                self.send_message(system_ques,  social_ques, interaction, floor_open= True)
                return

        self.send_message(system_ques, social_ques, interaction, floor_open =False)


    def categlog_input(self,  interaction, objective, system_reference:dict, social_ques:dict, illocution, emotional_state):
        import copy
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
       
  

        routing_info = system_reference[routing_key]
        social_ques[key]['illucionary_act'] = illocution['illucionary_act']
        social_ques[key]['speech_act'] = f"{social_ques[key]['illucionary_act']}_{social_ques[key]['perlocutionary_act']}"
        social_copy = social_ques[key].copy()
        cleaned = social_copy.pop("utterence")

        
        log = {"id": self.tracker_id, "text": interaction.utterance, "social_context": cleaned, "domain_context": routing_info, "emotional_state" : emotional_state}
        self.log_interactions(log)
        
        print()
        print(f"SOURCE -- {__name__}  method -- interact")
        print(f"Processing for Objective {objective}")
        return social_ques
    
    
    def send_message(self, system_reference, social_ques,  interaction, floor_open: bool):
        """Sends messages to the data stream for roouting and / or data processing."""
        self.turn = 'system'            # system has the floor
        self.floor_open = floor_open    # seems redundant but it is for clarity and to avoid conflicts with the floor settings in interact method
        self.Speaker.emit({"routing": system_reference, "context": social_ques, "data": interaction.context})
        



    def check_confirmation(self, reference, phrase:str):
        positive = ['yes', 'yeah', 'okay', 'sure', 'it is', 'yep', 'yes it is', 'confirm', 'confirmed']
        negative = ['no', 'nope', "it's not", "no it's not", "i don't think so", "denied", "false", 'it is not']

        phrase = phrase.lower()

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


    def receive_system_message(self, message, follow_up = False, pre_sequence = False):
        """ Handles incoming system messages and response activity. User respnses if they exist
        are populated with system response details. Floor and turn settings are activated"""

        print(f"SOURCE -- {__name__}  method -- receive_system_message")
        print(f"Follow up -- {follow_up}")


        import nltk
        system_message = Interpreter(interaction=message, data_stream=self.data_stream)
        tokens = system_message.syntax_analyzer.get_parts(system_message.utterance)
        pos = nltk.pos_tag(tokens)
        system_message.analyze_transformation(parts=pos)
        social = self.social_perception("illucionary_act", message, self.INTENTS)
        if follow_up:
            self.participant = system_message
            self.follow_up = True
            self.environment_active = True
     
        # -----------------------------------------------------------------

        self.preferred_response = self.adjacency_pairs[social['illucionary_act']]
        
        # if system_message.syntax['objective'] is StatementObjective.QUESTION:
        #     self.environment_active = True

        # if system_message.syntax['objective'] is StatementObjective.REQUEST:
        #     self.environment_active = True
        
        # if system_message.syntax['objective'] is StatementObjective.STATEMENT:
        #     self.environment_active = False

        
        if pre_sequence:
            self.environment_active = True
            self.floor_open = False
            self.follow_up = True
            self.post_message(message)
            try:
                QTimer.singleShot(6000, lambda: self.relay_pre_sequence())
            except Exception as e:
                logging.info(f"Error occurred while attempting to relay message -- {e}", exc_info=True)
                print(f"Error occurred while attempting to relay message -- {e}")
            return

        self.data_stream.display_message(message)
        self.floor_open = True
        return
  
            

    def relay_pre_sequence(self):
        self.data_stream.relay()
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


    def social_perception(self,aspect:str, sentence:str, keys:list):
        device = self.device
        model = None
        tokenizer = None
        # model = self.model

        if aspect == "illucionary_act":
            model = self.intent_model
            tokenizer = self.intent_tokenizer
        elif aspect == "sentiment":
            model = self.sentiment_model
            tokenizer = self.sentiment_tokenizer

        if not model or not tokenizer:
            return
        
        if model:
            model.to(device)

        result = self.predict(aspect, sentence, keys, model, tokenizer, device)
        print(f"\n'{sentence}'")
        print(f"  {aspect}: {result[aspect]}  confidence: {result['confidence']:.2f}")
        return result


    def predict(self, classifier:str, text:str, labels:list, model, tokenizer, device):
        print(f"Source -- {self} method -- predict")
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
