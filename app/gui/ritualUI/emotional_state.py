import random
import json
import copy
import pandas as pd



RESONANCE_TABLE = {
    "happy" : {
        "Contentment" : {"charge" : 1, "stability" : 1},
        "Serenity" : {"charge" : 2, "stability" : .9},
        "Compassion" : {"charge" : 3, "stabiility" : .8},
        "Gratitude" : {"charge" : 4, "stabiity" : .7},
        "Trust" : {"charge" : 5, "stability" : .6},
        "Pride" : {"charge" : 6, "stability" : .5},
        "Confidence" : {"charge" : 7, "stability" : .4},
        "Joy" : {"charge" : 8, "stability" : .3}
    },
    "sad" : {
        "charge" : (2, 10),
        "Disappointment" : {"charge" : 2, "stability" : .8}, 
        "Guilt" : {"charge" : 3, "stability" : .8},
        "Grief" : {"charge" : 4, "stability" : .7},
        "Sorrow" : {"charge" : 5, "stabiiity" : .6},
        "Lonely" : {"charge" : 6, "stability" : .5},
        "Shame" : {"charge" : 7, "stability" : .4},
        "Hopeless" : {"charge" : 8, "stability" : .3},
        "Despair" : {"charge" : 9, "starbility" : .2}
    },
    "angry" : {
        "charge" : (2, 10),
        "Irritation" : {"charge" : 2, "stability" : .6},
        "Frustration" : {"charge" : 3, "stability" : .5},
        "Jealousy" : {"charge" : 4, "stability" : .4}, 
        "Agression" : {"charge" : 7, "stabilility" : .2},
        "Rage" : {"charge" : 10, "stability" : .1}
    },
    "surprised" : {
        "charge" : (3, 10),
        "Disbelieve" : {"charge" : 3, "stability" : .5},
        "wonder" : {"chrge" : 5, "stability" : .3},
        "awe" : {"charge" : 5, "stabililty" : .2},
        "shock" : {"charge" : 8, "stability" : 1}
    },
    "disgust" : {
        "charge" : (3, 10),
        "Embarrasseent" : {"charge" : 5, "stability" : .3},
        "Contempt" : {"charge" : 6, "stability" : .2},
        "Revulsion" : {"charge" : 7, "stability" : .1}
    },
    "afraid" : {
        "charge" : (2, 10),
        "Doubt" : {"charge" : 2, "stabiilty" : .8},
        "Nervous" : {"charge" : 3, "stabilty" : .7},
        "Worry" : {"charge" : 4, "stability" : .6},
        "Anxiety" : {"charge" : 5, "stability" : .4},
        "Panic" : {"charge" : 7, "stability" : .2},
        "Terror" : {"charge" : .9, "stability" : .1}
    }
}








sad_population = { 
    'Grief' : ['Guilt', 'Discomfort', 'Doubt', 'Sorrow', 
               'Loneliness', 'Mournful', 'Loss', 'Regret', 
               'Heartbroken', 'Yearning', 'Lament', 'Despair', 
               'Shock', 'Anxiety', 'Hopeless', 'Desolation'], 

    'Guilt' : ['Embarrassment', 'Lonely', 'Shame', 'Worry', 
               'Anxiety', 'Hopeless', 'Jealousy', 'Discomfort', 
               'Unsettlement', 'Withdrawn', 'Suffering', 'Dread', 
               'Insecure', 'Sorry', 'Remorse'], 

    'Shame' : ['Sorrow', 'Hopeless', 'Jealousy', 'Disappointment', 
               'Guilt', 'Anxiety', 'Blame', 'Defeat', 
               'Emptiness', 'Weary', 'Deflation', 'Pity'], 

    'Sorrow' : ['Doubt', 'Worry', 'Embarrassment', 'Disappointment', 
                'Lonely', 'Hopeless', 'Discomfort', 'Longing', 
                'Loss', 'Hurt', 'Rejection', 'Sullen',  
                'Lament', 'Emptiness', 'Woe', 'Heartbroken', 
                'Forlorn', 'Disconsolate'],

    'Despair' : ['Anxiety', 'Doubt', 'Lonely', 'Pessimism', 'Anguish', 
                 'Helplessness', 'Misery', 'Heartbroken', 'Dismay', 'Suffering'], 

    'Disappointment' : ['Disbelief', 'Frustration', 'Irritation', 'Pessimism', 
                        'Discouragement', 'Rejection', 'Skepticism', 'Defeat', 
                        'Heartbroken', 'Deflation'], 

    'Lonely' : ['Sadness', 'Contentment', 'Hopeless', 'Longing', 
                'Loss', 'Isolation', 'Woe', 'Disconsolate',
                'Yearning', 'Vulnerability', 'Pessimism', 'Rejection',  
                'Emptiness', 'Abandonment', 'Dejection'], 

    'Hopeless' : ['Lonely', 'Despair', 'Yearning', 'Disillusionment',
                  'Insecure', 'Pessimism', 'Vulnerability', 'Despondence', 
                  'Woe', 'Defeat', 'Anguish', 'Discouragement', 
                  'Submissive', 'Helpless', 'Withdrawn', 'Suffering',
                  'Dejection', 'Brokenhearted', 'Affliction'] 
}

fear_population = { 
    'Anxiety' : ['Worry', 'Panic', 'Unease', 'Apprehension',  
                 'Alarm', 'Impulsive', 'Fretfulness', 'Trepidation',  
                 'Overwhelmed', 'Agitation', 'Frantic', 'Helplessness'],

    'Panic' : ['Confidence', 'Disbelief', 'Nervous', 'Irritation', 
               'Concern', 'Anxiety', 'Despair', 'Distraught', 
               'Anticipation', 'Fright', 'Doom', 'Paranoia',  
               'Terror'], 

    'Worry' : ['Concern', 'Hesitance', 'Guilt',
               'Timidity', 'Unease', 'Apprehension', 
               'Dismay', 'Uncertainty', 'Perplexion', 
               'Restlessness', 'Hypersensitivity', 'Hopeless',  
               'Cowardice', 'Frustration'],

    'Doubt' : ['Disbelief', 'Embarrassment', 'Disappointment', 'Nervous', 'Panic', 
               'Hesitance', 'Uncertain', 'Unease', 'Shyness', 
               'Pensive', 'Perplexion', 'Wary', 'Diffidence', 
               'Faltering', 'Weak', 'Untrusting', 'Hopeless'], 

    'Nervous' : ['Frustration', 'Irritation', 'Worry', 'Doubt',
                 'Anxiety', 'Timidity', 'Unease', 'Fright', 
                 'Restlessness', 'Cowardice', 'Trepidation', 
                 'Anticipation', 'Panic'],

    'Terror' : ['Awe', 'Panic', 'Despair', 'Anxiety', 
                'Dread', 'Horror', 'Dismay', 'Distraught', 
                'Agony', 'Hopeless', 'Revulsion'] 
}




disgust_population = { 
    'Revulsion' : ['Anxiety', 'Frustration', 'Despair', 'Embarrassment', 
                   'Contempt', 'Aggression', 'Shock', 'Rage', 
                   'Repulsed', 'Nauseated', 'Aversion'], 

    'Embarrassment' : ['Doubt', 'Anticipation', 'Anxiety', 'Disbelief', 
                       'Disappointment', 'Discomfort', 'Awkwardness', 'Irritation',
                       'Tense', 'Humility', 'Chagrin', 'Withdrawn', 
                       'Mortified', 'Shock', 'Revulsion', 'Shame'],

    'Contempt' : ['Doubt', 'Frustration', 'Jealousy', 'Embarrassment',
                  'Condescending', 'Revulsion', 'Sarcastic', 'Begrudging', 
                  'Impatient', 'Snide', 'Disdain', 'Cruelty', 
                  'Cynical', 'Derisive']
}


SUBORDINATE_TRANSFORMATIONS = {
    "happiness": {
        "joy": [
            "exciting", "excitingly", "cheerfully", "cheerful", "cheery", "cheer", "happiness", "glad", "ecstatic",
            "delightful", "delighted", "blissful", "amusing", "amuse", "amused", "enthusiastic", "euphoric", "gratifying",
            "gratified", "grateful", "satisfying", "thrilling", "thrill", "fulfilling", "fulfilled", "wonderful",
            "inspired", "inspiring", "lively", "eager", "eagerly", "happy", "excited", "joy", "joyfully", "joyous", 
            "great", "wonderful", "exquisite", "beautifuil"
        ],

        "pride": [
            "successfully", "successful", "confidently", "optimistic", "optimistically", "proud", "prideful", "pridefulness",
            "confident", "enthralled", "enthralling", "empowered", "empowering", "empower", "motivated", "motivation",
            "encourage", "encouragingly", "encouragement", "motivating", "esteemed", "dignified", "dignify", "contemptuous",
            "serene", "serenely", "steady", "lively", "eager", "eagerly", "proudly", "respectful", "respectfully",
            "respected", "respect", "proudly", "confidently"
        ],

        "contentment": [
            "peaceful", "peacefully", "peace", "calmness", "calmly", "relaxed", "chill", "grateful", "gracious", "thankful",
            "satisfied", "satisfying", "satisfy", "pleasurable", "pleasured", "pleasing", "pleasure", "enjoyed",
            "enjoyment", "enjoying", "relax", "relaxing", "comfort", "gentleness", "comforting",
            "compassion", "compassionately", "caringly", "restfully", "restful", "serene", "serenely", "aware",
            "grounded", "relief", "relieved", "relieving",  "content", "neutral", "contently"
        ],

        "trust": [
            "reassuringly", "reassurance", "reassured", "patient", "patiently", "calm", "calmly", "encouragingly",
            "encouragement", "hopeful", "hopingly", "trusting", "trusted", "peaceful", "peacefully", "consolation",
            "consolation", "relief", "relieving", "solace", "assured", "assurance", "optimistic", "optimistically",
            "positively", "trustingly", "confidently", "confidante", "respectful", "respectfully", "graciously",
            "gracious", "gratefully", "gently", "gentleness", "trust", "accountable", "accountability"
        ],

        "compassion": [
            "generously", "generosity", "gratefulness", "gracious", "caring", "caringly", "carefully", "gently", "gentle",
            "compassionately", "compassionate", "loving", "lovingly", "adoringly", "adore", "adored", "adoring",
            "positively", "gentleness", "reassuringly", "reassured", "peacefully", "peaceful", "serenely", "serene",
            "belovingly", "sympathetic", "sympathy", "empathy", "empathetic", "empathize", "sympathize", "compassion"
        ],

        "gratitude": [
            "grateful", "reassuringly", "reassurance", "reassured", "thankful", "thankfully", "peaceful", "peacefully", "loving",
            "lovingly", "kindly", "kind", "kindness", "compassionately", "compassionate", "respect", "respectfully",
            "respectful", "presence", "loyal", "loyalty", "trusting", "trustful", "gracious", "graciously", "comforting", "gratitude"
            
        ],

        "confidence": [
            "admiringly", "admired", "admiring", "hopeful", "hopefully", "positively", "excitingly", "reassuringly",
            "reassured", "reassurance", "encouragingly", "encouraged", "esteemed", "joyful", "gracious", "graciously",
            "confidently", "confident", "assured", "assuringly", "assurance", "triumphantly", "successfully",
            "successful", "respectfully", "optimism", "optimistically", "optimistic", "confident", "confidence", "confidently",
            "proudly", "proud"
        ],

        "serenity": [
            "tranquil", "calmness", "relaxed", "peaceful", "peacefulness", "content", "calmly", "gently", "stillness",
            "warmly", "comforting", "comfort", "gentleness", "quietude", "quietness", "relaxation", "grounded",
            "groundingly", "tenderly", "tenderness", "serene", "serenity"
        ]
    },
   "sadness": {
    "grief": [
        "sorrowful", "grieving", "bereaved", "bereavingly", "torturous", "defeated", "grieving", "miserable",
        "miserably", "miserableness", "unhappiness", "sadness", "isolated", "alone", "dreading",
        "sad", "depressed", "depressing", "depressingly", "misery", "heartbreaking", "heartbreak",
        "ashamed", "shamefully", "begrudgingly", "mourning", "mournfully", "mourn", "heartache",
        "anguish", "despairing", "lamentation", "woeful", "crying", "grief", "grieving", "grieved"
    ],

    "guilt": [
        "guilty", "shamed", "shameful", "shamefully", "dreading", "drudgingly", "isolated", "isolation",
        "sorrowful", "anxious", "anxiously", "paranoid", "paranoia", "regret", "regretfulness",
        "regretfully", "embarrassingly", "embarrassing", "humiliation", "humiliated", "tense",
        "tension", "concerned", "remorseful", "responsible", "weighted", "uneasy", "disrespectful",
        "insecurity", "uncertain", "uncertainty", "guilt"
    ],

    "sorrow": [
        "isolation", "isolated", "hurt", "misfortunate", "misfortune", "sorrowful", "unhappy",
        "heartbreak", "heartbreaking", "alone", "loneliness", "uncomfortable", "wasteful", "misery",
        "sad", "murky", "miserable", "morbid", "depressing", "depressed", "lonesome", "isolating",
        "hurting", "depressingly", "bleak", "desolate", "somber", "gloomy", "distressed",
        "distressingly", "somberly", "vacant", "emptiness", "grim", "discouraged", "sadness", "hurting",
        "sorrow", "heartbroken"
    ],

    "shame": [
        "shameful", "shamefulness", "ashamed", "remorse", "remorseful", "anxious", "anxiety",
        "deflated", "nervous", "weariness", "jealous", "envy", "envious", "pitiful", "shame"
        "embarrassment", "humiliation", "humiliated", "pathetic", "unwelcome", "unwanted",
        "unloved", "awkward", "awkwardness", "disgrace", "disgraced", "disgraceful", "guilty"
    ],

    "despair": [
        "helpless", "mourning", "awful", "wretched", "hopeless", "forgotten", "useless", "bleak",
        "desolate", "desolation", "dejected", "despairingly", "incapable", "hated", "unwanted",
        "despondent", "sorrowful", "despair",  "useless"
    ],

    "disappointment": [
        "pessimistic", "doubtful", "regretful", "discouraged", "discouragingly", "drudgingly",
        "unmotivated", "defeated", "sunken", "skeptic", "doubtfully", "frustrated", "frustration",
        "irritated", "irritatingly", "irritation", "annoying", "annoyed", "annoyingly",
        "dejection", "distress", "distressed", "distressing", "unfortunate", "misfortunate",
        "misfortune", "disillusioned", "displeased", "displeasure", "displeasing", "unpleased",
        "unsatisfied", "unsatisfying", "dissatisfied", "dissatisfying", "unhappy", "oppressed",
        "discomfort", "discontent", "sad", "fail", "failed", "failure"
    ],

    "lonely": [
        "dejected", "desiring", "wishful", "isolated", "isolation", "alone", "emptyhearted",
        "heartbreak", "unloved", "unwanted", "abandoned", "forgotten", "solitude", "solitary",
        "lonesome", "forlorn", "desolate", "secluded", "vulnerable", "desolation", "disregarded"
    ],

    "hopeless": [
        "pessimistic", "doubtful", "hopelessness", "dejected", "disillusioned", "cynical",
        "unassured", "impatient", "impatience", "anxious", "restless", "restlessness",
        "victimized", "hurt", "confusion", "confused", "misery", "miserable", "disconnected",
        "woeful", "defeated", "pointless", "wasteful", "wasted", "grieving", "grief", "loss",
        "cruelness", "senseless", "senselessness", "pointless", 
    ]
            },
    "afraid": {
        "anxiety": [
            "anxious", "unstable", "apprehensive", "uneasy", "uncomfortable", "impatient", "impatience",
            "impulsivity", "compulsive", "worried", "worrisome", "fretful", "dreadful", "alarmed",
            "uncertain", "paranoid", "unsettled", "unsettl  ing", "undecided", "overwhelming",
            "agitated", "agitatingly", "distracted", "scary"
        ],

        "panic": [
            "anxious", "concerned", "concerning", "frightened", "confident", "doomed", "afraid",
            "hopeless", "tormenting", "frenzied", "tense", "tension", "panicking", "freaking",
            "terrified", "terrifying", "worried", "excited", "worrisome", "fearful", "frantically",
            "excitedly", "sudden", "disturbed", "alarming", "alarmed", "dreadful", "hysterical",
            "hysterically", "agitation", "intimidated", "agitated", "dreading", "agitated", "doom"
        ],

        "worry": [
            "concerning", "concerned", "hesitant", "hesitating", "guilty", "ashamed", "embarrassed",
            "apprehensive", "uneasy", "perplexed", "restless", "restlessness", "dismayed",
            "hypersensitive", "sensitive", "uneasiness", "distress", "distressed", "nerving",
            "caution", "afraid", "scared"
        ],

        "doubt": [
            "hesitant", "standoff", "uncertain", "uncertainty", "pessimistic", "unsure", "skeptic",
            "skepticism", "disappointed", "disappointing", "wavering", "indecisive", "indecision",
            "unresolved", "unresolving", "suspicions", "suspicious", "mistrust", "distrust",
            "doubtful", "unwilling", "leery", "questionable", "cautious", "caution"
        ],

        "nervous": [
            "cowardly", "nervously", "concerned", "timid", "apprehensive", "worried", "restless",
            "restlessness", "anxious", "impatient", "impatience", "irritability", "agitated",
            "uptight", "insecure", "insecurity", "scared", "nervous"
        ],

        "terror": [
            "terrified", "horrified", "agonizing", "terrifyingly", "panicked", "petrified", "scared",
            "terrorized", "intimidated", "unnerved", "perturbed", "anxious", "shaken", "shocked",
            "fearful", "worried", "nervousness", "dismay"
        ]
            },
    "disgusted": {
        "revulsion": [
            "repulsive", "repulsed", "disgusted", "nauseated", "disgusting", "nauseating", "gross",
            "anxious", "frustration", "apprehension", "contemptuous", "embarrassed", "embarrassing",
            "humiliating", "shocked", "hostile", "aggressive", "furious", "hate", "disapprove",
            "disapproval", "distaste", "dislike", "abhorrent", "horrendous", "unnerved", "disugst", "disgusting", "disgusted"
        ],

        "embarrassment": [
            "discomforting", "humiliating", "humiliation", "disgrace", "disgraced", "insecure",
            "insecurity", "disgraceful", "uncomfortable", "nervous", "shameful", "ashamed",
            "surprised", "unexpected", "mortified", "self-conscious", "abashed", "bashful",
            "shy", "reserved", "agitated", "angry", "repulsed", "flustered", "upset"
        ],

        "contempt": [
            "cruel", "disrespectful", "disrespect", "begrudging", "snideful", "jealous", "envy",
            "envious", "doubtful", "guilty", "prideful", "cruelty", "desrespected"
        ]
    },
    "angry": {
        "rage": [
            "fury", "defy", "resistant", "resisting", "rebellious", "rebelling", "hysterical",
            "agitation", "agitated", "uncontrollable", "havoc", "delirious", "spiteful", "spite",
            "hate", "pissed", "hateful", "despise", "chaotic", "harmful", "destroy", "disruptive",
            "infuriated"
        ],

        "frustration": [
            "bitter", "bitterly", "offensive", "offensively", "distasteful", "unwanted",
            "impatient", "anxious", "nervous", "restless", "restlessness", "furious",
            "embarrassed", "temper", "aggressive", "angry", "grievance", "failure",
            "failing", "dissatisfied", "unsatisfied", "disgruntled", "bummed", "setback",
            "distressed", "distressful", "pissed", "irritated", "irritation", "annoyed",
            "annoyance", "annoying", "vexed", "obstructed", "anger", "angry", "pissed"
        ],

        "aggression": [
            "vindictive", "malevolent", "hostile", "bitter", "bitterness", "spiteful",
            "malicious", "petulant", "antagonistic", "animosity", "antagonizing",
            "loathing", "loathe", "frustrated", "angry", "rageful", "harmful",
            "excited", "repulsed", "contemptuous", "impatient", "impatience", "fuck", "fucking"
        ],

        "jealousy": [
            "spiteful", "spite", "hate", "disgraced", "hurt", "envy", "envious", "cruel",
            "cruelness", "repulsed", "bitter", "bitterness", "loathing", "loathe",
            "disgusted", "animosity", "malicious", "deceitful", "deceit", "distrust",
            "doubtful", "disregarded", "cheated", "hurting", "frustrated"
        ],

        "irritation": [
            "annoying", "annoyed", "resigned", "resignment", "frustrated", "frustrating",
            "irritability", "irritated", "pissed", "worried", "concerned", "impatient",
            "impatience", "disappointed", "disappointment", "disregarded", "harassed",
            "pestered", "bothered", "bothersome", "displeasing", "displeased",
            "contempt", "spite", "irrational", "stupid", "damn", "damnit"
        ]
    },
"surprised": {
    "shock": [
        "amazed", "amazing", "amazingly", "astounding", "astonished", "panicked",
        "nervously", "perplexingly", "worrisome", "worried", "afraid", "terrified",
        "startling", "unbelievable", "unexpected", "overwhelming", "overwhelmingly",
        "unexpectedly", "unforgettably", "unforgettable", "surprise", "surprising", "surprised","surprisingly"
    ],

    "awe": [
        "enthralled", "enthralling", "dazzling", "astonishing", "astonished",
        "joyful", "joyous", "enjoyment", "enjoying", "wonderful", "wonderfully",
        "amazing", "excited", "exciting", "mystifying", "engaging", "shocking",
        "reverent", "beautiful", "beautifully", "gorgeous", "perfect", "perfectly",
        "admiring", "admired", "admirable"
    ],

    "disbelief": [
        "bewildered", "bewildering", "confusing", "confused", "disorienting",
        "doubtful", "unconvinced", "uncertain", "faintly", "hesitantly",
        "curiously", "curious", "contemplative", "unbelievable"
    ],

    "wonder": [
        "amazed", "amazing", "shocked", "beauty", "wondrous", "wonderful",
        "unbelievable", "mystified", "astonished", "admiring", "admired",
        "admirable", "enchanted", "enchanting", "engaged", "engaging",
        "spectacular", "spectacle"
    ]
}
}


surprise_population = { 
    'Shock' : ['Worry', 'Amazement', 'Astoundment', 'Panic', 'Nervous',
               'Perplexed', 'Overwhelmed', 'Startled', 'Disbelief'], 

    'Awe' : ['Contentment', 'Joy', 'Excitement', 'Wonder',
             'Dazzled', 'Enthrallment', 'Astonishment', 'Mystified', 'Entranced'], 

    'Disbelief' : ['Doubt', 'Disappointment', 'Embarrassment', 'Contempt', 
                   'Confusion', 'Disoriented', 'Bewilderment',
                   'Distracted', 'Suspicious', 'Faint'], 

    'Wonder' : ['Joy', 'Contentment', 'Fluster', 'Dreamy', 
                'Entrancement', 'Absorption', 'Mysteriousness', 'Ecstatic'] 
}


happy_population = { 
    'Joy' : ['Contentment', 'Excitement', 'Wonder', 'Happiness', 
             'Playful', 'Optimism', 'Cheerfulness', 'Amusement', 
             'Fulfillment', 'Gratification', 'Delight', 'Thrilled', 
             'Enthusiasm', 'Liveliness', 'Inspired', 'Eagerness',
             'Zeal', 'Exuberance', 'Enthrallment', 'Glee', 
             'Awe', 'Bliss', 'Euphoria', 'Ecstasy'], 

    'Pride' : ['Hopefulness', 'Contempt', 'Serenity', 'Positivity',
               'Liveliness', 'Confidence', 'Fulfillment', 'Optimism',
               'Admiration', 'Enthrallment', 'Eagerness', 'Success',
               'Empowerment', 'Triumphant'], 

    'Contentment' : ['Gratitude', 'Serenity', 'Compassion', 'Peace', 
                     'Calm', 'Thankfulness', 'Present', 'Pride'],

    'Trust' : ['Serenity', 'Patience', 'Hopefulness', 'Affection',
               'Comfort', 'Positivity', 'Reassurance', 'Amity', 
               'Optimism', 'Empowerment', 'Humility'], 

    'Compassion' : ['Generous', 'Humility', 'Affection', 
                    'Admiration', 'Sympathy', 
                    'Adoration', 'Gratitude', 'Serenity'], 

    'Gratitude' : ['Serenity', 'Compassion', 'Kindness', 'Generous', 
                   'Warmth', 'Reassurance', 'Sympathy'], 

    'Confidence' : ['Contempt', 'Contentment', 'Pride', 'Admiration', 'Hopefulness',  
                    'Fulfillment', 'Reassurance', 'Empowerment', 'Triumphant', 
                    'Optimism', 'Trust'], 

    'Serenity' : ['Gratitude', 'Compassion', 'Contentment', 'Calm', 
                  'Patience', 'Peace', 'Lighthearted', 'Comfort', 
                  'Optimism', 'Trust', 'Hopefulness', 'Tranquility', 
                  'Reassurance', 'Affection', 'Admiration', 'Empowerment', 'Humility'] 
}



angry_population = { 
    'Rage' : ['Frustration', 'Anxiety', 'Aggression', 'Ferocious',
              'Furious', 'Defiant', 'Merciless', 'Hateful', 'Hostile'], 

    'Frustration' : ['Contempt', 'Confidence', 'Doubt', 'Embarrassment', 
                     'Disappointment', 'Aggression', 'Temperamental', 'Annoyance',
                     'Bitterness', 'Grumpy', 'Offended', 'Impatience', 
                     'Agitation', 'Vehemence', 'Cynical', 'Distress'], 

    'Aggression' : ['Sorrow', 'Frustration', 'Temperamental', 'Rebellious', 
                    'Tense', 'Livid', 'Vindictive', 'Defiant', 
                    'Territorial', 'Annoyance', 'Violent', 'Shame'],  

    'Jealousy' : ['Frustration', 'Revulsion', 'Contempt', 'Rage',  
                  'Displeasure', 'Sullenness', 'Aloofness', 'Petulance', 
                  'Spitefulness', 'Snide', 'Resentment', 'Cruelty', 'Hatefulness'],

    'Irritation' : ['Worry', 'Contempt', 'Disappointment', 'Doubt', 'Frustration',  
                    'Anxiety', 'Dismissive', 'Impatient', 'Annoyance',
                    'Petulance', 'Snide'] 
}



intent = ['inform', "argue", "debate", "question", "explore", "resolve", 'discuss', 'propose', 'observe', 'explain', 'admit', 'confirm', 'deny'] 
happy_gene_pool = ['Joy', 'Pride', 'Trust', 
                   'Compassion', 'Gratitude', 'Confidence','Serenity'] 
populations = ['happy', 'sad', 'angry', 'disgust', 'afraid', 'surprise']
sad_gene_pool = ['Grief', 'Guilt', 'Shame', 
                 'Sorrow', 'Despair', 'Disappointment', 'Lonely', 'Hopeless'] 
angry_gene_pool = ['Jealousy', 'Aggression', 'Frustration', 'Rage'] 
fear_gene_pool =['Anxiety', 'Panic', 'Worry', 'Terror', 'Doubt', 'Nervous'] 
surprise_gene_pool = ['Shock', 'Awe', 'Disbelief', 'Wonder'] 
disgust_gene_pool = ['Revulsion', 'Embarrassment', 'Contempt'] 

neutral_intent_state = ["conversational", "informative", "curious", "respectful", "reflective", "ambiguouus"] 
engaging_intent_state = ["persuasive", "reflective", "confrontational", "empathetic", "analytical", "creative"] 
passive_intent_state = ["conversational", "informative", "curious", "respectful", "neutral", "dreamstate"] 
lineage_map = [happy_population, sad_population, angry_population, 
               disgust_population,fear_population, surprise_population] 
keys_map = [happy_gene_pool , sad_gene_pool , angry_gene_pool, 
            disgust_gene_pool , fear_gene_pool , surprise_gene_pool ] 
wave_map = list(zip(populations, lineage_map)) 
population_map = list(zip(populations, keys_map)) 


new = []


def save_interaction(data : list):

    
    j_string = json.dumps(data, indent =  2)
    with open('practice.json', 'w') as json_file:
        json.dump(data, json_file, indent = 2)
    print(f"interaction {id} saved to file")

def save_evolution_log(log):
    with open('practice_dna.json', 'w') as file:
        json.dump(log, file, indent = 2 )
    print('log saved successfully')
def load_interactions():
    with open('angry_phrases.json', 'r') as json_file:
        data = json.load(json_file)
        
    return data
def load_evolution():
    with open('practice_dna.json', 'r') as file:
        data = json.load(file)


    
# df.to_csv("fiqa.csv", index=False)
#     df = pd.read_parquet("train-00000-of-00001.parquet")
    return data
def load_extras():
    with open('practice.json', 'r') as file:
        extras = json.load(file)
    return extras
def load_finance_phrases():
    df = pd.read_parquet("train-00000-of-00001.parquet")

    question_list = []
    response_list = []

    for index, row in df.iterrows():
        question = row['input']
        answer = row['output']
        
        question_list.append(question)
        response_list.append(answer)

    return question_list, response_list
# def get_id_number(entry_number):
#     entry_integer = int(entry)
def evolve_emotions(name : str, key : str, data : dict): 
    """
    Simulates the evolution of emotional states based on genetic inheritance and environmental adaptation.
    Iteation of emotional states is influenced by genetic drift, natural selection, and mutation.
        
    Parameters
    ----------
    name : str
        The name of the population (e.g., 'happy', 'sad').
    key : str
        The specific emotional gene being expressed (e.g., 'Joy', 'Sorrow').
    data : dict
        A dictionary mapping emotional genes to their possible expressions.
    identifier : int
        An identifier for the population instance.

    Returns
    -------
    tuple
        A tuple containing the dominant emotional gene, its expression, and a recessive emotional gene.

    Notes
    -----
    This function uses random selection to simulate genetic drift and natural selection in emotional states.
    It processes emotional inheritance through a recursive function to explore lineage maps.
    
    The function also considers the frequency of emotional expressions to determine adaptation to the environment.
    Frequent emotions may become dominant, while less frequent ones may be recessive.
    The function prints detailed information about the evolutionary process for debugging and analysis.

    See Also
    --------
    random.choice : Used for random selection of emotional genes and expressions.
    json : Used for loading and saving interaction data.
    check_emotional_inheritance : A nested function to recursively check emotional inheritance in lineage maps.
    process_state : A nested function to randomly select a mutation state from the populations.
    """
    population = name 
    surface = key 
    heritage = data 
    
    allele = None
    tide = None
    gene_pool = None 
    culture = None
    flow = None 
    reproduction = None 
    adaptation = None 

    emotion_valence = {} ## a dictionary to hold the frequency of emotional expressions
    ancestry = [heritage]

    
    print("Starting emotional evolution process.....")
    print(f"Initial population: {population}, Initial emotional gene: {surface}")
    # Calculate the frequency of each emotional expression in the lineage map and ppopulate the emotion_valence dictionary
    for population_genes in lineage_map:
        for gene, expressions in population_genes.items():
            for allele in expressions:
                if allele in emotion_valence:
                    emotion_valence[allele] +=1
                else:
                    emotion_valence[allele] = 1

    def stabalize_emotion(emotion):
        for lineage in lineage_map:
            if emotion in lineage:
                new_emotion = random.choice(lineage[new_emotion])
                return new_emotion
        return emotion

    
    def process_state():
        contrast = random.choice(populations) 
        if contrast == 'happy':
            drift = random.choice(happy_gene_pool) 
            random_emotion = random.choice(happy_population[drift]) 
        elif contrast == 'sad': 
            drift = random.choice(sad_gene_pool) 
            random_emotion = random.choice(sad_population[drift]) 
        elif contrast == 'angry':
            drift = random.choice(angry_gene_pool) 
            random_emotion = random.choice(angry_population[drift]) 
        elif contrast == 'afraid': 
            drift = random.choice(fear_gene_pool) 
            random_emotion = random.choice(fear_population[drift]) 
        elif contrast == 'disgust': 
            drift = random.choice(disgust_gene_pool) 
            random_emotion = random.choice(disgust_population[drift]) 
        elif contrast == 'surprise': 
            drift = random.choice(surprise_gene_pool) 
            random_emotion = random.choice(surprise_population[drift]) 
        return random_emotion
    


    def check_emotional_inheritance(emotion, population_dict, emotion_log, depth=0, max_depth=5, genes = None, alleles = None, exclude=None, migrations = None, migration_event = False):
        """
        Emotional inheritance checker that recursively explores lineage maps to find emotional traits.

        Parameters
        ----------
        emotion : str
            The emotional trait to check for inheritance.
        population_dict : dict
            A dictionary representing the population's emotional traits and their possible expressions.
        depth : int, optional
            The current depth of recursion (default is 0).
        max_depth : int, optional
            The maximum depth to explore in the lineage map (default is 5).
        exclude : dict, optional
            A dictionary of emotional traits to exclude from the search (default is None).

        Returns
        ------- 
        tuple
            A tuple containing the inherited emotional trait and the population dictionary it was found in.
        """

        if not emotion_log:
            drift_log = {}
        else:
            drift_log = emotion_log
        migrations = [] ## list of inherited genes (keys from lineage maps)
        

        if genes is None:
            genes = []
        else:
            genes = genes
        if alleles is None:
            alleles = []
        else:
            alleles = alleles
        if migrations is None:
            migrations = []
        else:
            migrations = migrations
        try:
            for key in population_dict:
                if key == emotion:
                    emotion_list = population_dict[key]
                    if emotion_list:
                        new_emotion = random.choice(random.sample(emotion_list, len(emotion_list)))
                        genes.append(emotion)
                        alleles.append(new_emotion)
                        drift = {'genes' : genes.copy(),
                                 'variations' : alleles.copy()}
                        drift_log['inheritance'] = drift
                        if depth + 1 >= max_depth:
                            return new_emotion, population_dict, drift_log

                    if migration_event:
                        matched_pop = None
                        for lineage in lineage_map:
                            for index, ( pop, lineage_dict) in enumerate(wave_map, start = 0):
                                if population_dict is lineage_dict:
                                    matched_pop = pop
              
                            migration_pair = (emotion, pop)
                            if migration_pair in migrations:
                                pass
                            else:
                                migrations.append({'selection' : new_emotion, 'familly' : pop})
                            if migrations:
                                drift_log['migration'] = migrations
                            
                            drift_log['migration'] = migrations
                            
                            inherited, source, final_log = check_emotional_inheritance(new_emotion, lineage, drift_log, depth = depth + 1, 
                                                                                       genes = genes, alleles = alleles, migrations = migrations, 
                                                                                       migration_event = True)

                            if inherited is None:
                                return new_emotion, population_dict, drift_log
                            ancestry = migrations[family] if migrations else []
                            final_log['diversity'] = (inherited, matched_pop)
                            return inherited, population_dict, final_log
                    else:           
                        inherited, source, final_log = check_emotional_inheritance(new_emotion, population_dict, log, depth = depth + 1, 
                                                                                   genes = genes, alleles = alleles)
                        if inherited is None:
                            return new_emotion, population_dict, drift_log
                        return inherited, source, final_log
        except RecursionError:
            print("Maximum recursion depth exceeded. Returning None.")
        except Exception as e:
            print(f"An error occurred: {e}")
        print("Didn't find an emotion in any dictionary at this depth. Returning None.")
        return None, None, drift_log

            
    for i , ( pop, keys ) in enumerate(population_map, start = 0): 
        if pop == population:
            location = i 
            gene_pool = keys            
            pop_keys = pop

    
   
    emotion_log = {}
    emotion_log['heritage'] = population
    
    tide = random.choice(random.sample(heritage[surface], len(heritage[surface])))

    undercurrent = random.choice(random.sample(heritage[surface], len(heritage[surface])))
    emotion_log['initial_genes'] = {'behavioral_gene' : surface, 'dominant_gene' : tide, 'recessive_gene' : undercurrent}
    
    drift, family, tracker = check_emotional_inheritance(tide, heritage, emotion_log)
    drift_results = copy.deepcopy(tracker)
    emotion_log['genetic_drift'] = drift_results

    if drift:
        tide = drift
        emotion_log['genetic_drift']['dominant_expression'] = tide
    else : 
        tide = tide
    
    drift, genes, log = check_emotional_inheritance(undercurrent, heritage, emotion_log) 
    recessive_results = copy.deepcopy(log)
    emotion_log['recissive_drift'] = recessive_results
    
    if drift:
        undercurrent = drift
        emotion_log['recissive_drift']['recessive_expression'] = undercurrent
    else:
        undercurrent = undercurrent
   
    inheritance = [] ## list of inherited genes (keys from lineage maps)
    ancestral_pool = [] ## list o dictionaries from lineage maps

    for lineage in lineage_map:
        flow, gene_dict, flow_log = check_emotional_inheritance(undercurrent, lineage, emotion_log,  migration_event=True) ## looks dominant emotional gene in each lineage map
        if flow is not None:
            inheritance.append(flow)
        if gene_dict is not None:
            ancestral_pool.append(gene_dict)
        if flow_log:
            emotion_log['genetic_flow'] = flow_log
    if not flow_log:
        emotion_log['genetic_flow'] = flow_log
    inheritable_genes = [allele for allele in inheritance if allele is not None] ## genes that are not None
    active_genes = [expression for expression in ancestral_pool if expression is not None] ## list of poulat;ons not None
    

    if inheritable_genes: # imlies interpopulational inheritance occured
        undercurrent = random.choice(random.sample(inheritable_genes, len(inheritable_genes)))
        inheritance_family = None
        for i, (name, family_dict) in enumerate(wave_map, start = 0):
            for key in family_dict:
                if undercurrent in family_dict[key]:
                    inheritance_family = name
        emotion_log['genetic_flow']['ancestery'] = {"gene" : undercurrent, "population" : inheritance_family}
        
    # matches the dictionary to the associated gene
    migration_map = list(zip(inheritance, active_genes))
    for loc, (gene, culture) in enumerate(migration_map, start = 0):
        if gene == undercurrent:
            location = loc
            culture = culture
    reproduction = ancestry + active_genes
    if 'natural_selection' not in emotion_log:
        emotion_log['natural_selection'] = {}
    if culture: # implies interpopulational inheritance occured
        print(f"found culture from migration map:  {culture}")
        
        family = reproduction[0]
        if culture is family: ## both dictionaries match
            if emotion_valence[undercurrent] > emotion_valence[tide]: # highe valence means more frequent emotion means stronger expression
                natural_selection = undercurrent ## the stronger emotion is selected for expression
                undercurrent = tide
                tide = natural_selection
                emotion_log['natural_selection']['frequency'] = {natural_selection : emotion_valence[tide], undercurrent: emotion_valence[undercurrent]}
                emotion_log['natural_selection']['selection'] = natural_selection
        else:
            for key in culture:
                if undercurrent in culture[key] or undercurrent in culture:
                    adaptation = key ## if found, tide is seleted f rom the new gene'
                    for i, ( pop, genes ) in enumerate(wave_map, start = 0):
                        if adaptation in genes:
                            migration_family = pop
                            if genes is family:
                                break
                            else:
                                migration_family  = migration_family
                                break

                    emotion_log['natural_selection']['family'] = migration_family
                    emotion_log['natural_selection']['adaptation'] = {'gene' : tide, 'adaptation': adaptation}
                    tide = random.choice(random.sample(culture[adaptation], len(culture[adaptation])))
                    emotion_log['natural_selection']['adaptive_response'] = tide


    print(reproduction)
    reproduction_gene = None
    pop = None
    if 'reproduction' not in emotion_log:
        emotion_log['reproduction'] = {}
    if reproduction: # reproduction occurs only if interpopulational inheritance occured
        zygotes = [key for culture_dict in reproduction for key in culture_dict]
        reproduction_gene = random.choice(random.sample(zygotes, len(zygotes)))
        inheritied_family_map = next((fm for fm in reproduction if reproduction_gene in fm), None)
        if reproduction_gene and reproduction_gene in inheritied_family_map:
            for pos, (name, keys_map) in enumerate(population_map, start = 0):
                if reproduction_gene in keys_map:
                    pop = name

                
            emotion_log['reproduction'] = {'family' : name, 'gene' : reproduction_gene}
            reproduction_gene = random.choice(random.sample(inheritied_family_map[reproduction_gene], len(inheritied_family_map[reproduction_gene])))
        inherited_expression = []
        inherited_expression_map = []
        if 'family_inheritance' not in emotion_log:
            emotion_log['family_inheritance'] = {}
        for genome in reproduction: ## all gene dictionaries in reproduction
            flow, diversity, family_inheritance_log = check_emotional_inheritance(tide, genome, emotion_log, migration_event=True) ## looks dominant emotional gene in each lineage map
            if flow is not None:
                inherited_expression.append(flow)
            if diversity is not None:
                inherited_expression_map.append(diversity)
            if family_inheritance_log:
                emotion_log['family_inheritance'] = family_inheritance_log
        if not family_inheritance_log:
            emotion_log['family_inheritance'] = family_inheritance_log
        
   

        if inherited_expression:
            tide = random.choice(random.sample(inherited_expression, len(inherited_expression)))
            new_family = None
            for i, (expression, gene_pool) in enumerate(zip(inherited_expression, inherited_expression_map), start = 0):
                if expression ==tide:
                    location = i
                    culture = gene_pool
                    for index, ( pop, genes ) in enumerate(wave_map, start = 0):
                        if tide in genes:
                            new_family = pop
                            if genes is family:
                                break
                            else:
                                emotion_log['reproduction']['new_family'] = new_family
                                break
            emotion_log['reproduction']['inherited_expression'] = tide
    
    
    if emotion_valence[tide] <= emotion_valence[undercurrent]:
        natural_selection = undercurrent
        undercurrent = tide
        tide = natural_selection
        emotion_log['gene_fequency'] = {tide : emotion_valence[tide], undercurrent : emotion_valence[undercurrent], 'selection' : natural_selection}
        print(f"after natural selection:   tide:  {tide}   undercurrent:  {undercurrent}")
    else:
        print(f"no change occcured:  tide:  {tide}  undercurrent:  {undercurrent}")
        emotion_log['gene_fequency'] = {tide : emotion_valence[tide], undercurrent : emotion_valence[undercurrent], 'selection' : tide}

        pass
    if 'mutation' not in emotion_log:
        emotion_log['mutation'] = {}
    for lineage in lineage_map:
        if tide in lineage:
            tide = random.choice(lineage[tide])
    for lineage in lineage_map:
        if undercurrent in lineage:
            undercurrent = random.choice(lineage[undercurrent])
    for lineage_dict in lineage_map:
        print(f"lineage dict type: {type(lineage_dict)}")
        for key in lineage_dict:
            if tide in lineage_dict[key] and undercurrent in lineage_dict[key]:
                emotion_log['mutation'] = {'surface_origin' : tide, 'mutation' : key}
                surface = key
            else:
                emotion_log['mutation'] = {}

    emotion_log = emotion_log
    emotion_log['emotional_state'] = {'behavioral' : surface, 'cognative' : tide, 'reaction' : undercurrent}
    return surface, tide, undercurrent, emotion_log





def sense_emotional_state(utterance:str, mood:str, objective:str):



    # print("LOACING INTERACTION FILES")
    # print("========================")

    # print()
    # print("INTERACTION GERATOR ACITVE")
    # print("==========================")

    # print("\n📝 Starting entry sequence...... Add a new entry (or type 'exit' as ID to quit):")

    sentence =  utterance.strip().lower()
    statement_objective = objective.strip().lower()

    if mood:
        if mood.strip().lower() == "expressive":
            population = 'surprise'
        elif mood.strip().lower() == 'directive':
            population = 'angry'
        elif mood.strip().lower() == 'exclamitive':
            population = 'surprise'
        elif mood.strip().lower() == 'imperative':
            population = 'happy'
        elif mood.strip().lower() == 'suggestive':
            population = 'happy'
        elif mood.strip().lower() == 'passive':
            population = 'sad'
        elif mood.strip().lower() == 'informative':
            population = 'happy'
        elif mood.strip().lower() == 'modal':
            population = 'happy'
        else:
            population = 'happy'
    else: 
        population = 'happy'
        mood = "neutral"


    heritage_map = zip(populations, lineage_map)
    
    print(f"Population selection:  {population}")

    heritage = None
    for i, (key, emotion_dict) in enumerate(heritage_map):
        if key == population:
            identifier = i
            heritage = emotion_dict

    expression = None
    if  population.lower() == 'happy':
        expression = random.choice(happy_gene_pool)
    elif  population == 'sad':   
        expression = random.choice(sad_gene_pool)
    elif  population == 'surprise':
        expression= random.choice(surprise_gene_pool)
    elif  population == 'angry':
        expression = random.choice(angry_gene_pool)
    elif  population == 'afraid':
        expression = random.choice(fear_gene_pool)
    elif  population == 'disgust':
        expression = random.choice(disgust_gene_pool)
    if not expression:
        expression  = "content"
    surface, dominant, recessive, log = evolve_emotions(population, expression, heritage)
    ems = (surface, dominant, recessive)

    new_entry = {
        'sentence': sentence,
        'emotional_state': ems,
        'heritage': population,
        'intent': intent,
        'mood': mood,
        'objective': statement_objective}
    return new_entry