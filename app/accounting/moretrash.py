class Check:
    def __init__(self):
        self.num = 0
        self.name = 'Zharon'


    def change_name(self, name):
        self.name = name


test = Check()
print(test.__dict__)
print(test.__dir__)
print(test.__getattribute__)