from pages_swag.login_page import Login_Page
import pytest

@pytest.mark.skip
def test_invalid_login(swaglab_page):

	login_page = Login_Page(swaglab_page)

	login_page.verify_error_message()

def test_verify_all_users_login(swaglab_page):
	login_page = Login_Page(swaglab_page)

	login_page.verify_all_users_login()


def test_valid_login(swaglab_page):


	login_page = Login_Page(swaglab_page)

	login_page.fill_username_password("standard_user","secret_sauce")
	login_page.click_login()

	login_page.verify_page_title()

#pytest tests_swag/test_login.py -v -s
#python -m pytest tests_swag/test_login.py -v -s