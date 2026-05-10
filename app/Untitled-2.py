



class Utterance:
    def __init__(self):
        self.gestures = []
        self.ammounts = []
        self.time = []
        self.verbs = []
        self.names = []
        self.subjets = []
        self.direction = []
        self.punctuation = []
        self.accounts = []
        self.classifications = []
        self.bills = []
        self.dates = []
        self.allocations = []
        self.income_sources = []
        self.balances = []
        self.budget = []
        self.system = []
        self.help = []


        self.pitch = 0
        self.cadence = None

name = 'Zharon'
clean = name.replace("_", " ").lower().strip()
print(clean)