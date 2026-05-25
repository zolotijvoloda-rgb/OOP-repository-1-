from user_module import User

class Privileges:
    def __init__(self, privileges=None):
        if privileges is None:
            self.privileges = [
                "Allowed to add message",
                "Allowed to delete users",
                "Allowed to ban users"]
        else:
            self.privileges = privileges

    def show_privileges(self):
        print("Список привілеїв адміністратора:")
        for privilege in self.privileges:
            print(f" * {privilege}")
class Admin(User):
    def __init__(self, first_name, last_name, email, location, username):
        super().__init__(first_name, last_name, email, location, username)
        self.priv = Privileges()