import language_library as lib


class Articulation:

    guidance_messages = lib.GUIDANCE_MESSAGES

    def __init__(self, spoken_terms : dict):
        self.parts_of_speech = spoken_terms
        self.subject_matter = None
        self.actions = None
        self.focus = None
        self.meaning = None


    def open_orientation(self):
        pass


    def articulate(self):
        for part, comments in self.parts_of_speech.items():
    