from pages.base_page import BasePage
class LoginPage(BasePage):
    path = "/login"
    def login(self, email, password):
        self.page.locator("#email").fill(email)
        self.page.locator("#password").fill(password)
        self.button("Login").click()
