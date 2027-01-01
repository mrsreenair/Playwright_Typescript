import pytest
from pages.login_page import LoginPage
@pytest.fixture
def login_page(page):
    login = LoginPage(page)
    login.open()
    login.close_messages()
    return login
