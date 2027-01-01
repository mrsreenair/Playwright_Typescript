import time
from playwright.sync_api import expect
from shop_steps import register
from pages.home_page import HomePage
def test_add_juice(login_page):
    email = f"tester{int(time.time())}@example.com"
    register(login_page.page, email, "Juice-1234")
    login_page.login(email, "Juice-1234")
    home = HomePage(login_page.page)
    home.add_to_basket("Apple Juice")
    expect(home.message("Placed Apple Juice")).to_be_visible()
