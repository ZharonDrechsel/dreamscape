# class Receiver():
#     message =   ''
#     def __init__(self, incomeing = ''):
        
#         self.incomeing = incomeing
#     def Listen(self):
#         self.message = self.incomeing
#         print(self.message)
#         # self.process_message()
#     # def process_message(self):
#     #     start = 0
#     #     words = []
#     #     for i, char in enumerate(self.message):
            
#     #         if char == ' ':
#     #             index = i
#     #             word = self.message[start:index-1]
#     #             start = index +1
#     #             words.append(word)
#     #     print(words)

# # receiver = Receiver()
# message = ''
# Receiver().Listen()

# receiver = Receiver()
# receiver.Listen()
# def process_message():
#     Receiver().message = 'Hello World'
#     print(message)

# process_message()
# # Receiver(message="You hear me")


class Receiver:
    def __init__(self):


        self.incoming_message = None
        self.receiver = self.Listen()
        
        


    def Listen(self):
        print(self.incoming_message)

receiver = Receiver()
receiver.incoming_message = "Hello World"
receiver.receiver



# message = ''
# message = "I didn't hear you."
# Receiver(message).Listen()
# # test = Receiver("You heard me all right")
# # test.process_me# receiver.message = "You heard me."
# # receiver.Listen()
# message = "you heard me"