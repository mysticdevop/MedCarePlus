from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

users = {}  # simple in-memory "database"

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        self.username = TextInput(hint_text="Username", multiline=False)
        self.password = TextInput(hint_text="Password", password=True, multiline=False)
        login_btn = Button(text="Login", on_press=self.login)
        signup_btn = Button(text="Go to Signup", on_press=lambda x: self.manager.current="signup")

        layout.add_widget(Label(text="Login Page", font_size=24))
        layout.add_widget(self.username)
        layout.add_widget(self.password)
        layout.add_widget(login_btn)
        layout.add_widget(signup_btn)

        self.add_widget(layout)

    def login(self, instance):
        uname = self.username.text
        pwd = self.password.text
        if uname in users and users[uname] == pwd:
            self.manager.current = "home"
        else:
            self.username.text = ""
            self.password.text = ""
            self.username.hint_text = "Invalid credentials"

class SignupScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        self.username = TextInput(hint_text="Choose Username", multiline=False)
        self.password = TextInput(hint_text="Choose Password", password=True, multiline=False)
        signup_btn = Button(text="Signup", on_press=self.signup)
        login_btn = Button(text="Back to Login", on_press=lambda x: self.manager.current="login")

        layout.add_widget(Label(text="Signup Page", font_size=24))
        layout.add_widget(self.username)
        layout.add_widget(self.password)
        layout.add_widget(signup_btn)
        layout.add_widget(login_btn)

        self.add_widget(layout)

    def signup(self, instance):
        uname = self.username.text
        pwd = self.password.text
        if uname not in users:
            users[uname] = pwd
            self.manager.current = "login"
        else:
            self.username.text = ""
            self.username.hint_text = "Username exists!"

class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation="vertical", padding=20, spacing=10)
        layout.add_widget(Label(text="Welcome to MedCarePlus!", font_size=28))
        logout_btn = Button(text="Logout", on_press=lambda x: self.manager.current="login")
        layout.add_widget(logout_btn)
        self.add_widget(layout)

class MedCarePlus(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name="login"))
        sm.add_widget(SignupScreen(name="signup"))
        sm.add_widget(HomeScreen(name="home"))
        return sm

if __name__ == "__main__":
    MedCarePlus().run()
