import pytest
from playwright.sync_api import expect
@pytest.mark.smoke
def test_title(page):
    page.goto("http://localhost:3000")
    expect(page).to_have_title("OWASP Juice Shop")
