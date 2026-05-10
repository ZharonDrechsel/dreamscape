from PySide6.QtCore import QObject
from app.gui.ritualUI import language_library 

import logging


logging.basicConfig(
    filename='dreamscape_comm.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class Translator(QObject):
    
    library = language_library
    social_roles = {"inquire": 'answer', 
                       "invite": 'accepte',
                       "ask": 'answer',
                       "inform": "acknowledge",
                       "request": 'accept',
                       }
    def __init__(self, data_stream  = None):
        
        self.data_stream = data_stream if data_stream else None
        self.conversation  = None
        self.user_state = None
        self.response_role = None

        self.evaluate_role()

    def evaluate_role(self):
        if 'speech_act' not in self.conversation:
            self.response_role = 'support'
        elif self.conversation['speech_act'] in self.social_roles:
            self.response_role = self.social_roles[self.conversation['speech_act']]
        else:
            self.response_role = 'support'

    # def retrive_from_cateloge(self, role: str, topic: str, action:str):
    #     speech_act = role if  role  in self.social_roles.values() else 'support'
    #     for key, lib in self.library.CONTEXT_MAP:
    #         if action == key:
    #             message = self.search_cateloge(role, action)
    #             return message
    def translate_discussion(self):
        self.evaluate_role()
        if 'proficiency' in self.conversation and self.conversation['proficiency'] == 'no proficiency':
            message = self.retrieve_from_catalog('messaging', 'greet8hng', 'welcome')
            return message
    def _get_welcome_message(self):
         message = self.retrieve_from_catalog(self.response_role, self.conversation['topic'], self.conversation['action'], 'no proficiency')
    
    def retrieve_from_catalog(self, role, topic):
        import random
        role = role if role in self.social_roles.values() else "support"
        archive = self.library.CONTEXT_MAP.get(role)
        if archive and topic in archive:
            return random.choice(archive[topic])

        return None

    # def search_catalog(self, role, topic):
    #     archive = self.library.CONTEXT_MAP.get(role)
    #     return archive.get(topic) if archive else None

    def check_conext(self):
        conditions = {"transactions"}

    def classify(self, word):
        goal = True
        value='hello'
        role = word

        match word:
            case 'inquire':
                if goal and not value and role:
                    pass
            case 'ask':
                pass
            case 'request':
                pass
            case 'invite':
                pass

    def adapt_cataloge(self):
        pass

    
    class Semantics:
        def __init__(self):
            pass



# Python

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
#     run_language_engine()