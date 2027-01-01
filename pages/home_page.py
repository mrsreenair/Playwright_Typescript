from pages.base_page import BasePage
class HomePage(BasePage):
    path = "/search"
    def add_to_basket(self, product):
        card = self.page.locator("mat-card", has_text=product)
        button = card.get_by_role("button", name="Add to Basket")
        button.click()
    def message(self, text):
        return self.page.get_by_text(text)
