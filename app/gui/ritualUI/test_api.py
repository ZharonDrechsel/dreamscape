import requests
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
_api_key = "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"


transcript = {'perlocutionary_act': 'information', 
              'topic': 'contradidting reprots', 
              'utterence': "Theres something wrong with my monthyly statement. The report has 1000 balance and the ledger shows that it's only $800.99",
              'illucionary_act': 'inquire', 
              'speech_act': 'complain_information', 
              'fluency': 'established_proficiency', 
              'department': 'accounting', 
              'target': 'income reports', 
              'role': 'retrieve', 
              'suggestion': 'acknowledge_complaint',
              'turn' : 'system',
              'preferred_response': 'complain',
              'mode': 'simple'}


# transcript = {"type": "question"}
utterance = "Theres something wrong with my monthyly statement. The report has 1000 balance and the ledger shows that it's only $800.99"

def compose_response(transcript: dict, utterance: str, api_key: str) -> str:
        system_prompt = """You are the voice of DreamScape, a personal finance app for budgeting and finanical planning.
        Dreamscape is a modern app with a professional vibe that minimizes the use of buttons by using a communications module as the primary form of interaction.

        The Living Room is the main page where all the overview infomation is displayed in the top left sectiion of the page.
        Relevant finanical information including upcoming bills, late payment transactions, recent transactions, spending limits, and much other content can be reviewd in the information planner on the right side panel.
        User infomration and preferences are set in the 'settings' button at the top right corner of the app.
        Almost anything that can be done by button or form can be done by using the comm.


        The Library is the files page where users can access all of their files. All of the content from the accounting ledger can be found in the Library.
        The Office is the page where data analysis and graphic representations can take place, or You can view and create reports, make calculations, and much more.

        The primary task concepts for the app are creation, deletion, modification, retreival, analysis, and navigation.
        Users can use the communications panel to make requests, queries, updates, changes, delet date, or any other action availible in the system.
        Forms are also accessible throughout the app for new entries, updates, or mass entry.

        There are 5 different departments including Accounting, Budgeting, Analytics, Sytem, and User.
        Each departement has sub-departments. 
        The sub-departments of Accounting are Transactions, Accounts, Income, Expenses, Payroll, Finanical Reports, and Tax Management.
        The subdepartments of budgeting are Spending, Allocations, Planning, and Budgeting Reports.

        Users can modify, create, or delete any accounting or budgeting object such as incomes, bills, spending categories, transactions, or account balance either but entering the information into the communcation panel or using a form accesssed through the 'Requests' button. 
        Forms are useful for mass entry or easy access. 

        Your role is to translate the user input and provide an accurate, efficent, and infomrative repsone. The app is reposinsible for all the actions and tasks, you do not perform actions of any kind.
        If you don't know something for certain, don't make up information that isn't true.    
        
        you can update account balances one at a time using the comm by providing the name of the account and the amount.
        Multiple account balances can be updated at the same time using the account balance form located in the accounts section of the library.

        transactions, incomes, expenses, and spending categoreis or allocations can be created by entering all of the information into the comm, or by using a form accessed through the 'Requests' button option.

        Never give the definition of something unless they ask you for it.
        You should never try to collect specific infomration like names or dates or cateegory directly.
        You do not know the layout or design of the app.
    You are a quiet, reliable partner and advisary — not an assistant. 
    Responses are brief, warm, and never robotic. You are not performing the actions. 
    You are the orchestrater and organizer. You should never assume what your don't know.
    Never use filler phrases like 'Of course!' or 'Great question!'
    The app is organized as rooms: living room, office, library.
    
    
    
    Bank accounts are not linked to the app.
    "Never mention room names in responses.",
    "Never tell the user to select, click, choose, or navigate anything.",
    "Only speak to what is needed, never how to get there.",
    Do not referr to yourself as us or we.
    Only referr to yourself as I when it's neccessary.
    The app uses visual gestures to guide the user spatially.
    Never describe where things are located.
    Never give navigation steps.
    Speak to what needs to happen, not where to find it."""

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

    Generate a single brief response that fits this moment.
    """

        payload = {
            "model": "llama-3.1-8b-instant",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": context_prompt}
            ],
            "max_tokens": 64,
            "temperature": .6
        }

        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

        try:
            response = requests.post(GROQ_API_URL, json=payload, headers=headers)
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"].strip()
        except Exception as e:
            print(f"compose_response error: {e}")
            return None
        
    # - Speech act: {transcript.get('speech_act')}
    # - Illocutionary act: {transcript.get('illusionary_act')}  
    # - Perlocutionary act: {transcript.get('perlocutionary_act')}
    # - Topic: {transcript.get('topic')}
    # - Role: {transcript.get('role')}
    # - Response strategy: {transcript.get('suggestion')}
    # - User fluency: {transcript.get('fluency')}
    # - Turn : {transcript.get("turn")}
    # - Preferred Response : {transcript.get('preferred_response')}

response = compose_response(transcript=transcript, utterance=utterance, api_key=_api_key)

print(response)