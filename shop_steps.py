def register(page, email, password):
    with page.expect_response("**/api/SecurityQuestions/"):
        page.goto("http://localhost:3000/#/register")
    page.locator("#emailControl").fill(email)
    page.locator("#passwordControl").fill(password)
    page.locator("#repeatPasswordControl").fill(password)
    page.get_by_role("combobox").click()
    page.get_by_role("option").first.click()
    page.locator("#securityAnswerControl").fill("juice")
    page.locator("#registerButton").click()
def login(page, email, password):
    page.goto("http://localhost:3000/#/login")
    page.locator("#email").fill(email)
    page.locator("#password").fill(password)
    page.get_by_role("button", name="Login", exact=True).click()
