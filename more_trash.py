


# discussion = { "subject" :  "", "memory_context" : [],"sytem_context" : [], "actions" : [] }


# test = {"subject": "accounts", "memory_context": ["words",], "system_context": [], "actions": ["update"]}

# discussion.update(test)

# print(discussion)

# discussion.clear()
# print(discussion)


class TestCase:
    value = 10
    def __init__(self):
        self.other = None

    def calculate(self,num):
        return num + self.value
    
go = TestCase()
minee = go.calculate(5)
print(minee)