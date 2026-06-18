from playwright.sync_api import expect

def test_successful_login(page):

    page.goto(
        "https://the-internet.herokuapp.com/login"
    )

    page.fill(
        "#username",
        "tomsmith"
    )

    page.fill(
        "#password",
        "SuperSecretPassword!"
    )

    page.click(
        "button[type='submit']"
    )

    expect(
        page.locator("#flash")
    ).to_contain_text(
        "You logged into a secure area!"
    )