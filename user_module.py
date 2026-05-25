class User:
    def __init__(self, first_name, last_name, email, location, username):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.location = location
        self.username = username
        self.login_attempts = 0
    def describe_user(self):
        print(f"Користувач: {self.first_name} {self.last_name} (@{self.username})")
    def greeting_user(self):
        print(f"Вітаємо, {self.first_name}!")
    def increment_login_attempts(self):
        self.login_attempts += 1
    def reset_login_attempts(self):
        self.login_attempts = 0