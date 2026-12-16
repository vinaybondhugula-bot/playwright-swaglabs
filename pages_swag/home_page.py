from playwright.sync_api import Page, expect

class Home_Page:

	def __init__(self,page:Page):
		self.page = page

		#locators
		self.all_products_title = page.locator(".inventory_item_name")
		self.all_products_title_description = page.locator(
			".inventory_item_desc")

	def verify_dashboard_products_title(self):
		
		products_name = self.all_products_title.all_text_contents()
		print("all users title:\n[")
		print("\n".join(products_name))
		print("]")

		print("Total Products:", self.all_products_title.count())

	def verify_dashboard_title_description(self):
		print("all users title Description:\n[")
		product_description = self.all_products_title_description.all_text_contents()
		print("\n".join(product_description))
		print("]")
		print(self.all_products_title_description.count())
		self.page.wait_for_timeout(2000)

	def verify_home_page(self):
		pass