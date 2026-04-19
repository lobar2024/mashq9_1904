class User:
    def __init__(self, name):
        self.name = name

    def role(self):
        return "User"

class Admin(User):
    def role(self):
        return "Admin"
