class User:
    def __init__(self, first_name, last_name, email, location, username):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.location = location
        self.username = username
        self.login_attempts = 0

    def describe_user(self):
        full_name = f"{self.first_name} {self.last_name}"
        print(f"\nПрофіль користувача: {self.username}")
        print(f"  Повне ім'я: {full_name}")
        print(f"  Email: {self.email}")
        print(f"  Локація: {self.location}")

    def greeting_user(self):
        print(f"Привіт, {self.first_name}! Раді бачити вас знову.")

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0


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
        print("Права доступу адміністратора:")
        for privilege in self.privileges:
            print(f" - {privilege}")


class Admin(User):
    def __init__(self, first_name, last_name, email, location, username):
        super().__init__(first_name, last_name, email, location, username)
        self.priv = Privileges()