class BasePage:
    path = "/"
    def __init__(self, page):
        self.page = page
    def open(self):
        self.page.goto("http://localhost:3000/#" + self.path)
    def button(self, name):
        return self.page.get_by_role("button", name=name, exact=True)
    def close_messages(self):
        self.button("Close Welcome Banner").click()
        self.button("dismiss cookie message").click()
