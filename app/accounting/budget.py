from PySide6.QtCore import Signal
from ..gui.ritualUI.response_data import missing_data
from .. import semantics
from . import accounting_responses
from ..response import SystemResponse
from ..process_messages import PROCESS, PROCESS_MESSAGES  # type: ignore
from .. import process_messages
from ..response import SystemResponse
from ..gui.ritualUI.coordinator import Coordinator
from .. import semantics as prep
# class Response(QObject):
#     def __init__(self, utterance):
#         self.utterance = utterance

# class Turn(QObject):
#     speaker = None
#     def __init__(self):
#         pass
import random

class Budgeting:
    response = Signal(str)
    

    def __init__(self, data_stream):
        
        self.data_stream  = data_stream
        self.process = PROCESS
        self.budget_coordinator = Coordinator(process_messages)
        self.end_of_process = False

        self.required_fields = {'name': [], 'float_amount': [], 'frequency': [], 'necessity': []}
        self.in_process = False
        if self.data_stream:
            self.data_stream.budgeting_request.connect(self.dispatch)
            self.data_stream.new_entry.connect(self.create_allocations)
            # self.data_stream.request.connect(self.route_message)

        self.STANDARDS = {"weekly" : ['weekly', 'weeekly', 'weeklly', 'wekly', 'weekkly', 'weeklyy', 'week'],
                 'monthly' : ['monthly', 'month', 'montly', 'monhly', 'monthlly', 'monthllyy', 'monthlyy','moth', 'monh'],
                 'biweely' : ['biweekly', 'bi-weekly', 'biweeekly', 'byweekly'],
                 'bimonthly' : ['bimonthly', 'bi-monthly', 'bymonlyly', 'bimonth', 'bimontly', 'bi-monly'],
                 'quarterly' : ['quarterly', 'quareerly', 'quaterly', 'qarterly', 'quarter', 'qarterly', 'qaurterly', 
                                'qartur', 'uarter', 'aurterly', 'quarely', 'quarterllly', 'qaruterly'],
                 'annually' : ['annually', 'annualy', 'yearly', 'yearlyy', 'yearrly', 'yarly', 'yealy', 
                               'anually', 'anuallly', 'annuallly', 'annual', 'anuall', 'annal', 'year',
                               'yearr']}


    def route_message(self, message):
        if not self.in_process:
            self.create_allocations(message)
        else:
            self.quality_control(message)
    


    def create_allocations(self, update_data):
        print(f"Source:    {self}     method:    create_allocations")
        print("accessed create_allocations in budgeting...")
        print(f"the flag is set to {self.data_stream.data_flag}")


        data = update_data['context'] if update_data['context'] else None
        context = data['expressions'] if data['expressions'] else None
        
        if self.data_stream.data_flag:
            print("processing for missing data or first entry............")
            message = PROCESS_MESSAGES['process_new_entry'][0]
            print(F"message:   {message}")

            self.budget_coordinator.configure(
                                        pending_action =self.resume,
                                        reference_files=self.required_fields,
                                        process_log = self.process['create_fields']
                                                                                )
            # self.budget_coordinator.create_job('create_fields')
            print(f"required fields::   {self.budget_coordinator.reference_files}")

            
            # response = SystemResponse(speaker='budgeting', response=message, follow_up=True, preferred=False, pre_sequence = True)
            # self.refernce_response = response
            print("preparing data and seting process to True")
            self.in_process = True
            print("starting process........")
            self.data_stream.system_information_request("budgeting", message, follow_up = True, pre_sequence = True)
            return
        print(f"Source -- {self}  method -- create_allocations")
        print("checking for necessity field:")
        if 'necessity' in data:
            print(f" necessity value: {data['necessity']}")
        else:
            print("The field was not even found for some reason")
        fields = {'name': [], 'float_value': [], 'frequency': [], 'necessity': []}
        field_names = ['name', 'float_value', 'frequency', 'necessity']
        
        for file in data:
            if file in fields:
                fields[file] = data[file]


        print("printing fields")
        print(fields)

        # if 'name' not in data:
        #     name_field = []
        # else:
        #     name_field = data['name']
        # fields = {'name': name_field, 'frequency': data['frequency'], 'float_value': data['float_value'], 'necessity': data['necessity']}
        

        if any(not x for x in fields.values()):
            print(" found a missing field ...")
            for key, value in fields.items():
                if not value:
                    print(f"missing field {key}... sending to match.....")
                    update = self.find_values(key, data, context)  
                    print(f"update found -- {update}")
                    if update:
                        fields[key] = [update]
                        print(fields)
        print(fields)
            # for f, w in data.items():
            #     if f in fields and not w:
                    
            #         print("Printing data upddates from budgeting.....")
            #         print(updates)
            #         fields = {"name": updates['name'], 'frequency': updates['frequency'], 'float_value': updates['float_amount'], 'necessity': updates['necessity']}
                   
        if fields and any(not x for x in fields.values()): 
              first_message = "I'm sorry, some of the information got lost in translation. The following  fields are missing"
              
              triggers = {"name": False,
              "float_value": False,
              "frequency": False,
              "necessity": False }

              for file in field_names:
                  if not fields[file]:
                      triggers[file] = True

              
              self.data_stream.relay_system_message('budgeting', first_message)
              for f, trigger in triggers.items():
                if trigger:

                    self.data_stream.relay_system_message('budgeting', f"The {f} field is missing a value")
              self.data_stream.finalize_update()
              return
  
        
        name = semantics.account_context(files = fields, folder='name')
        frequency = semantics.validate_context(files = fields, folder='frequency')
        necessity = semantics.validate_context(files = fields, folder='necessity')
        amount = semantics.validate_context(files = fields, folder='float_value')

        update = {'name': name, 'frequency': frequency, 'necessity': necessity, 'amount': amount}
        self.data_stream.file_manager.add_allocation(update)
        self.data_stream.file_manager.save_allocations()
        self.data_stream.finalize_update(notification = f"A new allocation for {name} has been added to your personal expenses")
        # self.data_stream.send_message(f"A new allocation for {name} has been added to your personal expenses")
        return


        # if add_fields:
        #     working_data = self.create_allocation_folders(data=working_data, fields= add_fields)
        #     print(f"printing the dict with the updated fields:")
        #     print(working_data)
        #     print()

        # print("checking data integrity...........")
        # failed, failed_fileds = self.check_entry_values(working_data)
        # print(f"faile:  {repr(failed)}, failed fields:  {failed_fileds}")
        # need = semantics.account_context(files = working_data, folder = 'necessity', index = 0)

        # if failed_fileds and len(failed_fileds) > 1:
        #     print(f"the number of failed fields is {len(failed_fileds)}")
        #     follow_up = True
        #     print("setting follow up to true", follow_up)
        
        # if failed:
        #     cache = {'data': data, 'slot': self.create_allocations} 
        #     message = accounting_responses.get_message_context({'information_request': 'request_name'})
        #     response = SystemResponse(response=message, context = {'information_request': 'request_name', 'follow_up': 'request_frequency'},
        #                             reference = 'name', follow_up=follow_up )
        #     self.data_stream.system_information_request(response, pending = cache)
        #     return

        # if not data['necessity']:
        #     cache = {'data': working_data, 'slot': self.create_allocations} 
        #     message = accounting_responses.get_message_context({'information_request': 'request_frequency'})
        #     response = SystemResponse(response=message, context = {'information_request': 'request_frequency'},
        #                           reference = 'frequency', follow_up=follow_up )
        #     self.data_stream.system_information_request(response, pending = cache)
        #     return
        # print("the value has been updated")
        # print(data)

    def dispatch(self, message):
        if self.in_process:
            self.resume( message)
        else:
            self.reqeust_follow_up() #  or something htat isn't processing

    def continue_process(self, response):
        print("Conitinuing the update process.....")
        if not self.budget_coordinator.processing:
            print("This is the first step")
            self.budget_coordinator.update_process() # sets first step in process, 
            print(f"turn construction unit:   {self.budget_coordinator._tcu}")
        print(f"current step:   {self.budget_coordinator.processing}")

        step = self.budget_coordinator.processing
        commuincations  = step['context']
        print(commuincations)
        self.budget_coordinator.message_log = step['context']
        message = accounting_responses.get_message_context(self.budget_coordinator.message_log )
        print("the next message to display to th euser is :")
        print(message)
        from PySide6.QtCore import QTimer
        # response = SystemResponse('budgeting', message, pre_sequence=False)
        self.data_stream.relay_system_message("budgeting", message, follow_up = True)


 
    def resume(self, message):

        if not self.budget_coordinator.processing:
            self.continue_process(message)
        else:
            self.accept_reply(message)



    def accept_reply(self, message):
        if not message:
            print("SOMETHING WENT TERRIBLY WRONG!")
            return
        reference = self.budget_coordinator.processing['reference']
        if self.budget_coordinator._tcu == (self.budget_coordinator.end_of_process):
            self.end_of_process = True
        else:
            self.budget_coordinator.update_process()
        print("updated the coordinator process.....")
        print(self.budget_coordinator._tcu)
        print(self.budget_coordinator.processing)        


        
        print(f"found reference:       {reference}")
        print("Reference files....")
        print(self.budget_coordinator.reference_files)
        self.budget_coordinator.reference_files[reference].append(message)
        print("updated reference files")
        print(self.budget_coordinator.reference_files)

        if self.end_of_process:
            print(f"process ending at step {self.budget_coordinator._tcu}")
            self.end_of_process = False
            self.data_stream.data_flag = False
            self.create_allocations(self.budget_coordinator.reference_files)
            # self.budget_coordinator.end_process()
            
            # self.data_stream.send_message('send some message that it is complete')
            return

        self.continue_process(message)          

        
        






    def reqeust_follow_up(self, context, continue_interaction = False):
        next_question = None
        if 'follow_up' in context:
            next_question = context['follow_up'] if 'follow_up' in context else None
        if not next_question:
            self.data_stream.send_notification("Something got lost in translation. Sorry for the inconvenience")
            return
        message = accounting_responses.get_message_context(next_question)
 
        if message:
            # follow_up = SystemResponse(response = message, reference = context['reference'], 
            #                              context= {'confirmation': 'missing_income_account'}, 
            #                              preferred = True, follow_up = continue_interaction)
            self.data_stream.system_information_request("budgeting", message, follow_up = continue_interaction)


    def check_entry_values(self, data):
        failed = False
        folders = []

        name = semantics.account_context(files=data, folder='name', index = 0)
        freq = semantics.account_context(files=data, folder='frequency', index = 0)

        if not name or not freq:
            failed = True
        if not name:
            folders.append('name')
        if not freq:
            folders.append('frequency')
        
        return failed, folders

    def update_fields(self, first_package, second_packag):
        if 'context' in first_package:
            for term in first_package:
                if term in ['weekly', 'monthy', 'bi-weekly', 'monthly']:
                    if 'frequency' in second_packag:
                        second_packag['frequency'].append(term)
                 

    def create_allocation_folders(self, data, fields):
        for name in fields:
            if name not in data:
                data[name] = []
        return data


    def find_values(self, file:str,  data: dict, context):
        

            field  = file
            print("Printing data upddates from budgeting.....")
            print(f"checking match for value {field}")
            match field:
                case 'name':
                    if 'account_name' in data and data['account_name']:
                        return data['account_name'][0]
                    value = self.evaluate_expression(data, context)
                    return value 

                case 'float_value':
                    print("I should not see this print.....")
                    value = prep.float_context(data['context'])
                    return value
                case 'frequency':
                    print("Missing freq in budget data......")
                    if 'recurrence' in data and data['recurrence']:
                        return data['recurrence'][0]
                    for words in context: 
                        for k, v in self.STANDARDS.items():
                            if words[0] in v:
                                return k
                    return None
                
                case 'necessity':
                    print("missing neciessity looking for match")
                    for pair in data['expressions']:
                        if pair[0] in ['need', 'necessity', 'must', 'needed']:
                            return 'need'
                        elif pair[0] in ['want', 'desire', 'optional', 'wanted', 'wants']:
                            return 'want'
                    return None




    def evaluate_expression(self, data: list, context):
        print("evaluating budgeting expressions expressions.............")
        print(data['expressions'])
        for i, part_of_speech in enumerate(data['expressions']):
            if part_of_speech[0] == 'allocations':
                print("this is anallocation")
                if context[i -1][1] == 'NN':
                    print(" the previous word is a Noun Phrase")
                    try:
                        print("attempting to retieve te previous word")
                        if context[i-1]:
                                print(context[i-1][0])
                        return context[i-1][0]
                    except IndexError:
                        print("out of bounds.......")
            elif part_of_speech[0] == 'for' and context[i+1][1] in ['NN', "NNS"]:
                print("found a 'for' prepositino in the word")
                if part_of_speech[0+1] not in ['a', 'an','you', 'us' ,'them', 'our', 'the']:
                    return context[i+1][0]
                else:
                    try:
                        return context[i+2]
                    except IndexError:
                        print("list is out of bounds.............")

            elif part_of_speech[1] == 'NNS':
                print("found a noun subject in te word and returning")
                return data['expressions'][i][0]
  
        return None
                





            



# class Turn(QObject):
#     def __init__(self, data_stream):
#         super().__init__()

#         self.data_stream = data_stream

#         self.data_stream.turn.connect(self.get_turn)

#     def get_turn(self, turn: str, message):
#         if turn == 'system_request':
#             self.data_stream.request_information(message)