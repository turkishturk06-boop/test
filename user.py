import os

class User:
    def __init__(self):
        self.username = None
        self.password = None
        self.is_logged_in = False
        self.load_admin()

    def load_admin(self):
        # Program açıldığında diskte kayıtlı admin var mı kontrol eder
        if os.path.exists("users.txt"):
            with open("users.txt", "r") as f:
                data = f.read().split(",")
                if len(data) == 2:
                    self.username, self.password = data[0], data[1]

    def register(self, username, password):
        self.username = username
        self.password = password
        # Diske kaydet
        with open("users.txt", "w") as f:
            f.write(f"{username},{password}")
        print(f"\n[SİSTEM] Admin hesabı '{self.username}' diske kaydedildi.")

    def login(self, entered_username, entered_password):
        if self.username == entered_username and self.password == entered_password:
            self.is_logged_in = True
            return True
        return False

active_user = User()