from playwright.sync_api import Page, expect


class Login_Page:

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator(
            "[data-test='error']"
        ).filter(
            has_text="Epic sadface: Username is required"
        )
        self.page_title = page.get_by_role(
            "heading", name="Swag Labs", exact=True)
        self.page_heading = page.get_by_role(
            "heading", name="Products", exact=True)
        self.second_title = page.locator(".title").filter(
            has_text="Products")

    def fill_username_password(self):
        self.username.fill("standard_user")
        self.password.fill("secret_sauce")

    def click_login(self):
        expect(self.login_button).to_be_visible()
        self.login_button.click()

    def verify_error_message(self):
        self.username.fill("")
        self.password.fill("")
        self.login_button.click()

        expect(self.error_message).to_contain_text(
            "Epic sadface: Username is required"
        )
    def verify_page_title(self):
        title = self.page.title()
        print("Browser title:", title)
        assert title == "Swag Labs"

        print("Current URL:", self.page.url)
        expect(self.second_title).to_be_visible()
        expect(self.second_title).to_have_text("Products")


