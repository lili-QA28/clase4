from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.user_inp = "input[data-test='username']"
        self.password_inp = "input[data-test='password']"
        self.login_btn = "input[data-test='login-button']"
        self.error_msg = "[data-test='error']"

    def navigate(self, base_url: str):
        self.page.goto(base_url)

    def login(self, username, password):
        self.page.fill(self.user_inp, username)
        self.page.fill(self.password_inp, password)
        self.page.click(self.login_btn)

    def get_error_message(self):
        if self.error_msg:
            return self.error_msg.text_content()
        return ""
