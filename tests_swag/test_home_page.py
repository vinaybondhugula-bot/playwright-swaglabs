from pages_swag.login_page import Login_Page
from pages_swag.home_page import Home_Page

def test_home_page(swaglab_page):

	login_page = Login_Page(swaglab_page)
	login_page.fill_username_password("standard_user","secret_sauce")
	login_page.click_login()
	login_page.verify_page_title()

	home_page = Home_Page(swaglab_page)
	home_page.verify_dashboard_products_title()
	home_page.verify_dashboard_title_description()

#pytest tests_swag/test_home_page.py -v -s


