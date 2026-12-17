from playwright.sync_api import Page, expect


class Login_Page:

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_button = page.locator("#login-button")
        #error message when login with empty details.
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
        #all user in loginpage
        self.login_credentials = page.locator(".login_credentials")
        #all password in login page.
        self.login_password = page.locator(".login_password")

        #locked_out_user error
        self.locked_out_user = page.locator(".error-message-container").filter(
            has_text="Epic sadface: Sorry, this user has been locked out.")
        #menu icon
        self.menu = page.locator(".bm-burger-button")
        #logout
        self.logout = page.locator("#logout_sidebar_link") 

    def fill_username_password(self,username,password):
        self.username.fill(username)
        self.password.fill(password)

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
    def verify_all_users_login(self):
        # usernames = self.login_credentials.evaluate_all("""
        #     elements => Array.from(elements[0].childNodes)
        #     .filter(node => node.nodeType == Node.TEXT_NODE)
        #     .map(node => node.textContent.trim())
        #     .filter(text => text !== "")
        #     """)
        username_text = self.login_credentials.inner_text()
        usernames = [user.strip() for user in username_text.splitlines()[1:]]
        print(usernames)

        password_text = self.login_password.inner_text()
        password = [user.strip() for user in password_text.splitlines()[1:]]
        print(password)

        for user in usernames:
            self.username.fill(user)
            self.password.fill(password[0])
            self.login_button.click()
            if self.locked_out_user.is_visible():
                print(self.locked_out_user.inner_text())
                assert self.locked_out_user.inner_text() == "Epic sadface: Sorry, this user has been locked out." 
            else:    
                title = self.page.title()
                print("Browser title:", title)
                assert title == "Swag Labs"
                expect(self.menu).to_be_visible()
                self.menu.click()
                expect(self.logout).to_be_visible()
                self.logout.click()

    def verify_page_title(self):
        title = self.page.title()
        print("Browser title:", title)
        assert title == "Swag Labs"

        print("Current URL:", self.page.url)
        expect(self.second_title).to_be_visible()
        expect(self.second_title).to_have_text("Products")

    def verify_user_logout(self):
        expect(self.menu).to_be_visible()
        self.menu.click()
        expect(self.logout).to_be_visible()
        self.logout.click()


