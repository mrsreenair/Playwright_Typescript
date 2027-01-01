import pytest
from playwright.sync_api import expect
@pytest.mark.smoke
def test_wrong_password(login_page):
    login_page.login("amy@example.com", "wrong-one")
    error = login_page.page.get_by_text("Invalid email or password.")
    expect(error).to_be_visible()
