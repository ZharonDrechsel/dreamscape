# -*- coding: utf-8 -*-
# """
# translator.py

# Translator — active process layer.
# Takes raw Interpreter state and produces a clean, resolved package
# ready for Communications to emit without further interpretation.

# Two package types:
#     'command'       — operational, routed to departments
#     'conversational'— social, routed to Communications/response system
# """

# from enum import Enum
# from .gui.ritualUI import language_library as lib


# class PackageType(Enum):
#     COMMAND        = "command"
#     CONVERSATIONAL = "conversational"


# class Translator:
#     """
#     Translates Interpreter state into a clean resolved package.

#     Parameters
#     ----------
#     interpreter : Interpreter
#         Fully analyzed Interpreter instance.
#         Expected to have run:
#             - analyze_transformation()
#             - interperet_social_intent()
#             - interpret_message()
#             - route_command() or route_request() etc.
#     """

#     def __init__(self, interpreter):
#         self.interpreter = interpreter
#         self.package = {}

#     def translate(self, objective, context):
#         """
#         Main entry point.
#         Determines package type and builds the appropriate package.

#         Returns
#         -------
#         dict : resolved package ready for emit
#         """
#         from .interpreter import StatementObjective  # avoid circular import

#         if objective is StatementObjective.COMMAND:
#             self.package = self._build_command_package(context)
#         else:
#             self.package = self._build_conversational_package()

#         return self.package

#     # ─────────────────────────────────────────────────────────────
#     #  COMMAND PACKAGE
#     #  Operational — routed to departments for execution
#     # ─────────────────────────────────────────────────────────────

#     def _build_command_package(self, objective, context, reference, files):
#         """
#         Builds a clean command package from resolved semantics.
#         Only populated fields travel — empty fields are dropped.
#         """
#         semantics = context
#         internal = reference   
#         word_reference = files

#         # extract only populated data fields
#         data = self._extract_populated(word_reference)
#         if semantics['action'] == 'create' and internal ['target'] == 'transactions':
#             message = self.prepare_action_message(internal['department'], internal['target'], data)
#             if message:
#                 print(message)

#         return {
#             "type" : PackageType.COMMAND.value,
#             "request": f"{semantics.get("action")}_{internal.get("target")}",
#             "department": internal.get('department'),
#                 "data" : data
#         }

        
#         # return {
#         #     "type":       PackageType.COMMAND.value,
#         #     "department": internal.get("receiver"),
#         #     "target":     internal.get("target"),
#         #     "action":     internal.get("role"),
#         #     "intent":     semantics.get("intent"),
#         #     "data":       data,
#         #     "confidence": self.interpreter.confidence,
#         # }

#     # ─────────────────────────────────────────────────────────────
#     #  CONVERSATIONAL PACKAGE
#     #  Social — routed to Communications for response selection
#     # ─────────────────────────────────────────────────────────────

#     def _build_conversational_package(self, social_context, system_context, files):
#         """
#         Builds a clean conversational package from social intent,
#         objective type, and conversational context resolution.
#         """
#         context = social_context
#         internal = system_context
#         data = files
        
#         intent = context['social_act']
#         # syntax     = self.interpreter.syntax
#         # semantics  = self.interpreter.semantics
#         # context    = self.interpreter.context

#         # social intent result
#         # intent     = speech_act.get("intent")     if isinstance(speech_act, dict) else speech_act
#         # confidence = speech_act.get("confidence") if isinstance(speech_act, dict) else None
#         # all_probs  = speech_act.get("all_probs")  if isinstance(speech_act, dict) else {}

#         # objective subtype (modal, system_request, help_request etc.)
#         objective = objective
#         # objective_subtype = self._resolve_objective_subtype(syntax)

#         # response strategy from pair
#         strategy = self._resolve_strategy(intent, objective)

#         # topic and suggestion from conversational context
#         topic      = context.get("topic")
#         suggestion = context.get("suggestion")
#         # social_act = semantics.get("social_act")

#         # only populated data fields
#         data = self._extract_populated(context)

#         return {
#             "type":              PackageType.CONVERSATIONAL.value,
#             "social_intent":     intent,
#             "confidence":        confidence,
#             "all_probs":         all_probs,
#             "objective":         objective.value if objective else None,
#             "objective_subtype": objective_subtype,
#             "social_act":        social_act,
#             "topic":             topic,
#             "suggestion":        suggestion,
#             "strategy":          strategy,
#             "data":              data,
#         }

#     # ─────────────────────────────────────────────────────────────
#     #  STRATEGY RESOLUTION
#     #  Adjacency pair logic — social_intent + objective → strategy
#     # ─────────────────────────────────────────────────────────────

#     def _resolve_strategy(self, intent, objective):
#         """
#         Resolves response strategy from social intent + objective pair.
#         This is the adjacency pair map.
#         """
#         from .interpreter import StatementObjective

#         if not intent or not objective:
#             return "collect"

#         pair_map = {
#             # request pairs
#             ("request", StatementObjective.COMMAND):    "execute",
#             ("request", StatementObjective.REQUEST):    "acknowledge",
#             ("request", StatementObjective.QUESTION):   "acknowledge",
#             ("request", StatementObjective.STATEMENT):  "acknowledge",

#             # inquire / ask pairs
#             ("inquire", StatementObjective.QUESTION):   "inform",
#             ("inquire", StatementObjective.STATEMENT):  "inform",
#             ("ask",     StatementObjective.QUESTION):   "inform",
#             ("ask",     StatementObjective.STATEMENT):  "inform",

#             # complain pairs
#             ("complain", StatementObjective.STATEMENT): "guide",
#             ("complain", StatementObjective.QUESTION):  "guide",
#             ("complain", StatementObjective.REQUEST):   "acknowledge",

#             # confirm pairs
#             ("confirm", StatementObjective.STATEMENT):  "acknowledge",
#             ("confirm", StatementObjective.QUESTION):   "acknowledge",

#             # greet pairs
#             ("greet",   StatementObjective.STATEMENT):  "greet",

#             # explain / inform pairs
#             ("explain", StatementObjective.STATEMENT):  "receive",
#             ("inform",  StatementObjective.STATEMENT):  "receive",

#             # invite pairs
#             ("invite",  StatementObjective.REQUEST):    "acknowledge",
#             ("invite",  StatementObjective.QUESTION):   "acknowledge",
#             ("invite",  StatementObjective.STATEMENT):  "acknowledge",
#         }

#         strategy = pair_map.get((intent, objective))

#         # fallback — if no pair match, collect more info
#         return strategy if strategy else "collect"

#     # ─────────────────────────────────────────────────────────────
#     #  OBJECTIVE SUBTYPE
#     #  Preserves modal, system_request, help_request etc.
#     # ─────────────────────────────────────────────────────────────

#     def _resolve_objective_subtype(self, syntax):
#         """
#         Extracts objective subtype from syntax state.
#         Preserves the richer signal from check_interoggative.
#         """
#         if syntax.get("modal"):
#             return "modal"

#         speech_act = self.interpreter.speech_act
#         if isinstance(speech_act, str):
#             return speech_act  # system_request, help_request, choice_request etc.

#         return None

#     # ─────────────────────────────────────────────────────────────
#     #  DATA EXTRACTION
#     #  Only populated fields travel — empty lists/dicts dropped
#     # ─────────────────────────────────────────────────────────────

#     def _extract_populated(self, context):
#         """
#         Filters context dict to only include populated fields.
#         Empty lists, empty dicts, and None values are dropped.
#         Syntax and expression working memory is excluded.
#         """
#         EXCLUDE = {"syntax", "expressions", "dependencies", "context"}

#         populated = {}
#         for key, value in context.items():
#             if isinstance(value, list) and len(value) == 0:
#                 continue
#             if isinstance(value, dict) and len(value) == 0:
#                 continue
#             populated[key] = value

#         return populated
    

#     def prepare_action_message(self, action, department, target, info):

#         ACTIONS = {"entry":     ['accounts']}

#         match (action, target):
#             case ('create', 'transactions'):
#                 try:
#                     return (f"A transaction has been created and added to the ledger.\n\n"
#                                     f"- {info['transaction_type'][0]}\n"
#                                     f"- {info['float_amount'][0]}\n"
#                                     f"- {info['date'][0]}")
#                 except IndexError:
#                     print("no value was stored in the file")
