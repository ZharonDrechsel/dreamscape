
RESPONSE_VERBS = ['start', 'end', 'guide', 'welcome', 'assist', 'converse', 'inform']


PROCESS_MESSAGES = {"process_new_entry":  ["Since this appears to be your first entry , I need to collect the  "
                                    "information one poiece at a time so I can record all the required details.  "
                                    "Moving forward you can just make new entries using the comm."]}



PROCESS = { "create_fields":  {1: {"context":{"information_request": 'request_account_name'}, 'reference': 'name'},
                                     2: {"context":{'information_request': 'request_frequency'}, 'reference': 'frequency'},
                                    3: {"context":{'information_request': 'request_amount'}, 'reference': 'float_amount'},
                                     4: {"context":{'information_request': 'request_necessity'}, 'reference': 'necessity'}}}


process = "some form of:"

ORIENTATION_PACKAGE = {"orientation" : { "intro" : ["That's okay, I can help you get started. Let me do a quick system check to see what your ledger looks like.",
                                                          "Let me help you get oriented. I'll do a quick status check to see what you need.",
                                                          "If your stuck or lost I can help guide you through system. Let me familiarlize mmyself with your settings real quick.",
                                                          "I can help you get started! let me check  your system status real quick.",
                                                          "Let's help you get situatione. I'm going to chek you're ledger, hang on a moment."],
                                        "transactions" : ["It doens't look like you have any transactions logged yet, i'f you'd like, show you how to make new entries, edit, delete, and view all your activity."]},
                                        "accounts" : ["You're accoun balances are empty. If you're just getting started, it's importatn to populate any balances before doing anything else.",
                                                              "You can change all balances at once by using the form accessed near the your content directery. Or you can just enter the account name and amount into the comm."]}


INTRO_PACKAGE = {"greeting" : { "welcome" : ["Looks like you're just getting started! If you're ever unsure what to do or need assistance finding anything, you can just ask for help and I'll do my best to guide you.\n\nAs we get to know each other it'll become easier for me to understand what you need. The more you interact, the more I learn!",
                                             "Welcome! To get you started, anything you need to know, just ask in the communication panel at the botom. I can guide you from there."]}}


"That's okay, I can help you get started. Let me check your files real fast."
"Let me help you get oriented. I'll do a quick system check to see what your status is"
"etc"

"Tha's = I"
"Let - me" "help you"
"I can show you how"
" these sentences are all.. transitional. "

"so....."
"Nount phrase, verb phrase of some action most likely, normally folloed by mor context  but can be 'I can help you'."

import re


