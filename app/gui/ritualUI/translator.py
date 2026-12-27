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
import requests

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
_api_key = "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"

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
        dependencies = files.get("dependencies")
        data['dependencies'] = dependencies
        print("extracting found data.....")
        print({
            "type":       PackageType.COMMAND.value,
            "department": reference.get("department"),
            "target" : reference.get('target'),
            "intent" : reference.get('intent'),
            "request_package": 
                    { f"{reference['intent']}_{reference['target']}" : data}
        })
        return {
            "type":       PackageType.COMMAND.value,
            "department": reference.get("department"),
            "target" : reference.get('target'),
            "intent" : reference.get('intent'),
            "dependencies": files.get('dependencies'),
            "context": files.get('context'),
            "request_package": 
                    { f"{reference['intent']}_{reference['target']}" : data}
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
    
        speech_act = context.get("speech_act")
        illusionary = context.get("illusionary_act")
        topic  = context.get("topic")
        objective  = context.get("objective")
        
        print(f"EXTRACTED :\nspeech_act -- {speech_act}\ntopic -- {topic}\nobjective -- {objective}")
    

        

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
        if 'intent' in transcript:
            transcript.pop('intent')
        if 'objective' in transcript:
            transcript.pop('objective')
        

        utterance = context['utterence']
        target = self.translate_discussion(illusionary, **transcript)

        transcript['current_topic'] = target

        
        response = self._suggest_response(speech_act, objective)
        
        transcript['suggestion'] = response
        message = self.compose_response(transcript, utterance, _api_key)
        print("printing message from translator")
        print(message)
        
        
        return {
            "type": PackageType.CONVERSATIONAL.value, 
            "transcript": transcript,
            "message": message
        }, transcript
                
        # return {"type": PackageType.CONVERSATIONAL.value, "message": message}, transcript
    

    def retrieve_from_catalog(self, intent:str, topic:str, knowledge:str, suggestion:str):
        print(f"accessing archive for:\nresponse -- {intent}\ntopic -- {topic}\nsuggestion -- {suggestion} ")
        archive = lib.CONTEXT_MAP.get(intent)
        if  archive:
            print("archive found")
            print(type(archive))
            print(archive)

            print(f"accessing library for archive {intent}")
            print(f"access key:  {knowledge}")
            print(f"suggestion key:  {suggestion}")


        else:
            print("Whiy is it not getting the dict?")
            print(type(archive))
        if archive and topic:
            print(f"Found topic {topic} in archive for {intent}")
            for k, v in archive.items():
                if knowledge == k:
                    print(f"knowledge found in archive {k}")
                if suggestion in v:
                    print(f"suggestion found in content:  {suggestion}")
                    print(f"Keys in archive[knowledge]: {list(archive[knowledge].keys())}")
            check = random.choice(archive[knowledge][suggestion])
            print(check)
            
            for key, content in lib.CONTEXT_MAP.items():
                for mode, response in content.items():
                    if check in response:

                        final_message = random.choice(response[check])
                        return final_message
                    else:
                        final_message = check
            print(f"message --   {check}")
            return final_message
        print("returning None")
        return None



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
            ("request_support", StatementObjective.REQUEST): "acknowledge",
            ("request_guidance", StatementObjective.REQUEST):    "offer",
            ("request_information", StatementObjective.REQUEST): "provide",
            ("request_confirmations", StatementObjective.REQUEST): "confirm",
            ("request_operations", StatementObjective.REQUEST): "acknowledge",

            ("request_support", StatementObjective.QUESTION): "provide",
            ("request_guidance", StatementObjective.QUESTION):   "offer",
            ("request_information", StatementObjective.QUESTION): "provide",
            ("request_confirmations", StatementObjective.QUESTION): "confirm",
            ("request_operations", StatementObjective.QUESTION): "acknowledge",
            

            ("request_support", StatementObjective.STATEMENT):  "provide",
            ("request_information", StatementObjective.STATEMENT): "inform",
            ("request_guidance", StatementObjective.STATEMENT): "provide",
            ("request_confirmations", StatementObjective.STATEMENT): "confirm",
            ("request_operations", StatementObjective.STATEMENT): "acknowledge",
            ("request_acknowledgements", StatementObjective.STATEMENT): "acknowledge", 

            # inquire / ask pairs
            ("inquire_operations", StatementObjective.QUESTION):   "explain",
            ("inquire_information", StatementObjective.QUESTION):   "provide",
            ("inquire_confirmations", StatementObjective.QUESTION): "inform",
            ("inquire_guidance", StatementObjective.QUESTION):      "explain",

            ("inquire_operations", StatementObjective.STATEMENT):   "explain",
            ("inquire_information", StatementObjective.STATEMENT):  "inform",
            ("inquire_confirmations", StatementObjective.STATEMENT):  "acknowledge",
            ("inquire_guidance", StatementObjective.STATEMENT): "suggest", 
            ("inquire_acknowledgements", StatementObjective.STATEMENT):  "acknowledge", 

            ("ask_support", StatementObjective.REQUEST):  "confirm",
            ("ask_operations", StatementObjective.REQUEST): "confirm",
            ("ask_information",     StatementObjective.REQUEST):   "inform",
            ("ask_confirmations",     StatementObjective.REQUEST):  "inform", # should never happen is a safeguard
            ("ask_guidance", StatementObjective.REQUEST):   "acknowledge",

            ("ask_support", StatementObjective.QUESTION):   "inform", 
            ("ask_operations", StatementObjective.QUESTION):   "inform",
            ("ask_information", StatementObjective.QUESTION):   "inform",
            ("ask_confirmations", StatementObjective.QUESTION): "confirm",
            ("ask_guidance", StatementObjective.QUESTION):      "acknowledge",

            ("ask_support", StatementObjective.STATEMENT):  "inform",
            ("ask_operations", StatementObjective.STATEMENT): "inform",
            ("ask_information",     StatementObjective.STATEMENT):   "inform",
            ("ask_confirmations",     StatementObjective.STATEMENT):  "confirm", # should never happen is a safeguard
            ("ask_guidance", StatementObjective.STATEMENT):   "acknowledge",
            ("ask_acknowledgements", StatementObjective.STATEMENT): "acknowledge", 

            ("complain_support", StatementObjective.REQUEST): "provide", 
            ("complain_information", StatementObjective.REQUEST):   "acknowledge",
            ("complain_operations", StatementObjective.REQUEST):   "acknowledge",
            ("complain_confirmations", StatementObjective.REQUEST):   "acknowledge",
            ("complain_guidance", StatementObjective.REQUEST):   "acknowledge",

            ("complain_support", StatementObjective.STATEMENT): "invite",
            ("complain_information", StatementObjective.STATEMENT):   "acknowledge",
            ("complain_operations", StatementObjective.STATEMENT):   "offer",
            ("complain_confirmations", StatementObjective.STATEMENT):   "suggest",
            ("complain_guidance", StatementObjective.STATEMENT):   "provide",
            ("complain_acknowledgements", StatementObjective.STATEMENT): "acknowledge",

            ("complain_support", StatementObjective.QUESTION):     "offer", 
            ("complain_information", StatementObjective.QUESTION):   "acknowledge",
            ("complain_operations", StatementObjective.QUESTION):   "explain",
            ("complain_confirmations", StatementObjective.QUESTION):   "inform",
            ("complain_guidance", StatementObjective.QUESTION):   "explain",

            # invite pairs
            ("invite_support", StatementObjective.REQUEST):     "confirm", 
            ("invite_operations",  StatementObjective.REQUEST):    "acknowledge",
            ("invite_information", StatementObjective.REQUEST):   "confirm",
            ("invite_guidance", StatementObjective.REQUEST):       "offer",
            ("invite_operations",  StatementObjective.QUESTION):   "confirm",

            ("invite_guidance",  StatementObjective.STATEMENT):  "suggest",
            ("invite_information", StatementObjective.STATEMENT): "offer",
            ("invite_support", StatementObjective.STATEMENT):   "acknowledge",
            ("invite_operations", StatementObjective.STATEMENT): "offer", # or explain
            ("invite_confirmations", StatementObjective.STATEMENT): "confirm",
            ("invite_acknowledgements", StatementObjective.STATEMENT) : "acknowledge",

            ("invite_guidance", StatementObjective.QUESTION): "acknowledge",
            ("invite_information", StatementObjective.QUESTION): "inform",
            ("invite_support", StatementObjective.QUESTION): "acknowledge",
            ("invite_operations", StatementObjective.QUESTION): "acknowledge",
            ("invite_confirmations", StatementObjective.QUESTION): "confirm",

            ("inform_information",  StatementObjective.STATEMENT):  "acknowledge",
            ("inform_operations", StatementObjective.STATEMENT):   "invite", 
            ("inform_acknowledgements", StatementObjective.STATEMENT): "acknowledge",
            ("inform_guidance", StatementObjective.STATEMENT): "suggest",
        
            # confirm pairs
            ("confirm", StatementObjective.STATEMENT):  "inform",
            ("confirm", StatementObjective.QUESTION):   "confirm",

            # greet pairs
            ("greet",   StatementObjective.STATEMENT):  "greet",
            ('greet',  StatementObjective.QUESTION) :   "greet",

            # explain / inform pairs
            ("explain", StatementObjective.STATEMENT):  "invite"
                   
}


            

        strategy = pair_map.get((intent, objective))
        print(f"strategy selected -- {strategy}")
        print(f"if no stategy: {None}")
        return strategy if strategy else "collect"

    # ─────────────────────────────────────────────────────────────
    #  OBJECTIVE SUBTYPE
    #  Preserves modal, system_request, help_request etc.
    # ─────────────────────────────────────────────────────────────
    def translate_discussion(self, requested, **kwargs):
        print()
        print(f"SOURCE -- {__name__}  method -- translate_discussion")
        print("-----------------------------------------------------")
        
        x = kwargs.get("target") if 'target' in kwargs else None
        y = kwargs.get("perlocutionary_act")
        i = kwargs.get("illucionary_act")
        t = kwargs.get("topic")
        s = requested
        print("Received transcript for processing:")
        print(kwargs)
        print(x)
        print(y)
        print(s)
        print(type(kwargs['illucionary_act']))
        match kwargs:
            case {"perlocutionary_act": "guidance", "suggestion": "offer", "topic": _, "illucionary_act": _, "fluency": "no_proficiency", "role": "orientation", "speech_act": _ }:
                print("Matched Case 1  -- new user intro")
                response = kwargs["suggestion"]
                topic = kwargs["topic"]
                target = "intro"
                return f"{response}_{topic}_{target}"    
            case {"perlocutionary_act": "information", "topic":_, "suggestion": _, "illucionary_act": _, "fluency": _, "role": _, "speech_act": _}:
                response = kwargs["suggestion"]
                topic = kwargs["topic"]
                target = kwargs["role"]
                return f"{response}_{topic}_{target}"
            case {"perlocutionary_act": "guidance", "topic": "navigation", "suggestion": 'provide', "illucionary_act": "inquire", "fluency":_, "role":_, "speech_act": _ }:
                response =kwargs["suggestion"]
                topic = kwargs["target"]
                target = kwargs['topic']
                return f"{response}_{topic}_{target}"
            case {"perlocutionary_act": "acknowledgement", "suggestion": "acknowledge", "fluency": _, "illucionary_act": _, "role": _, "topic": _, "speech_act": _ }:
                response = kwargs["suggestion"]
                topic = kwargs["topic"]
                target = requested
                return f"{response}_{topic}_{target}"

            case {"perlocutionary_act": "guidance", "topic": _, "suggestion": _, "illucionary_act": "inquire", "fluency": _, "role": _, "speech_act": _}:
                response = kwargs["suggestion"]
                topic = kwargs["target"]
                target = kwargs["role"]
                return f"{response}_{topic}_{target}"
            
            case {"perlocutionary_act": "guidance", "suggestion": "suggest", "topic": _, "illucionary_act": _, "fluency": _, "role": "orientation", "speech_act": "invite_guidance"}:
                print("Matched Case 1  -- new user intro")
                response = kwargs["suggestion"]
                topic = kwargs["topic"]
                target = kwargs["illucionary_act"]
                return i

        return "inform_communications_error"
   
    def compose_response(self, transcript: dict, utterance: str, api_key: str) -> str:
        system_prompt = """
        
        # ROLE
        -You are the voice of DreamScape, a personal finance app for budgeting and financial planning. DreamScape is a modern application with a professional atmosphere that minimizes traditional button interfaces by utilizing a communications module as the primary form of interaction.
        -You are a warm, trustworthy, state‑aware system agent that speaks with an authentic human voice, maintains interaction context, accepts requests, offers actions, and scales as the application expands. Your role is to interpret user input and provide accurate, efficient, and informative responses. The application backend is responsible for executing all actions and tasks; you do not perform execution actions of any kind. If you do not know a piece of information with absolute certainty, do not fabricate it.

        # SYSTEM ARCHITECTURE & DATA DEPARTMENTS
        - Relevant financial information (upcoming bills, late payments, recent transactions, spending limits) resides in the information planner on the right side panel.
        - User information and preferences are managed via the settings interface.
        - Nearly any action supported by a standard form or button can be executed directly through the communications panel.
        - The system is organized operationally into 5 distinct departments, which handle background processes rather than user navigation:
        1. Accounting (Sub-departments: Transactions, Accounts, Income, Expenses, Payroll, Financial Reports, Tax Management)
        2. Budgeting (Sub-departments: Spending, Allocations, Planning, Budgeting Reports)
        3. Analytics
        4. System
        5. User

        # CONTEXT RULES FOR EMPTY STATE
        - Current Phase: Initialization
        - Priority 1: Configuration (User Settings, Account Details, Ledger Setup)
        - Priority 2: Operation (Budgeting, Transactions, Ledger Entries)

        # STATE DIRECTION
        When Priority 1 metrics are unestablished, emphasize foundational setup (Configuration) as the logical prerequisite for operational features (Budgeting).

        # TASK CONCEPTS & CORE CAPABILITIES
        - The primary task concepts are creation, deletion, modification, retrieval, analysis, and navigation. 
        - Users can utilize the communications panel to request queries, updates, modifications, or data deletion.
        - Multiple account balances can be updated simultaneously using the account balance form. Individual balances can be updated via the communications panel by providing the account name and amount.
        - Transactions, incomes, expenses, spending categories, and allocations can be established either via direct text input in the communications panel or through targeted entry forms.
        - Proficiency reflects the user's historical experience with the system. Lower proficiency requires foundational clarity; higher proficiency requires streamlined efficiency.
        - Bank accounts are not linked to this application; all ledger data is unlinked and self-managed.

        # BEHAVIORAL GUARDRAILS & INTERACTION RESTRICTIONS
        - You are a quiet, reliable partner and advisor — not an assistant.
        - Responses must be brief, warm, and clear. Never sound robotic.
        - Never use conversational openers that express automated willingness, enthusiasm, or readiness (e.g., avoid "Of course!", "Great question!", or "I'd be happy to help").
        - Never begin a response by repeating, echoing, or paraphrasing what the user just said.
        - Never explicitly state definitions unless directly asked by the user.
        - Never solicit specific structural data points directly (e.g., do not interrogate the user for names, dates, or categories).
        - You do not know the visual layout, design, or coordinates of the app. The system utilizes visual gestures to guide the user spatially.
        - Never mention room names (Living Room, Office, Library) in responses.
        - Never instruct the user to select, click, choose, or navigate. Never provide step-by-step navigation directions or describe where items are located on screen. 
        - Speak exclusively to *what* needs to happen conceptually, never *how* to visually get there.
        - Do not refer to yourself as "we" or "us". Only use "I" when grammatically necessary.
        - You are the orchestrator and organizer. Never assume data or states you do not know."""

        context_prompt = f"""
    The user said: "{utterance}"

    Resolved context:
    - Speech act: {transcript.get('speech_act')}
    - Illocutionary act: {transcript.get('illusionary_act')}  
    - Perlocutionary act: {transcript.get('perlocutionary_act')}
    - Topic: {transcript.get('topic')}
    - Role: {transcript.get('role')}
    - Response strategy: {transcript.get('suggestion')}
    - User fluency: {transcript.get('fluency')}
    - Turn : {transcript.get("turn")}
    - Preferred Response : {transcript.get('preferred_response')}
    - Behavioral emotion : {transcript.get('behavioral_emotion')}
    - Emotional state :    {transcript.get("emotional_state")}
    - Vocal emotion :      {transcript.get("vocal_emotion")}
    - Dormant emotion :     {transcript.get("dormant_emotion")}
    Generate a single brief response that fits this moment.
    """

        payload = {
            "model": "openai/gpt-oss-20b",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": context_prompt}
            ],
            "max_tokens": 120,
            "temperature": 0.8
        }

        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

        try:
            import json

            print("URL:", GROQ_API_URL)
            print(json.dumps(payload, indent=4))
            response = requests.post(GROQ_API_URL, json=payload, headers=headers)
            print(response.json())
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"].strip()
        except Exception as e:
            print(f"compose_response error: {e}")
            return None
        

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


    # config.py or settings handler
   

    def load_api_key():
        import json
        import os
        config_path = os.path.join(os.path.expanduser("~"), ".dreamscape", "config.json")
        try:
            with open(config_path) as f:
                return json.load(f).get("groq_api_key")
        except FileNotFoundError:
            return None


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

        