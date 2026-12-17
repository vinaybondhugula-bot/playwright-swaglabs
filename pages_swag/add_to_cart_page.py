from playwright.sync_api import Page, expect


class Add_To_Cart:
    
    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.slb_addtocart = page.locator("#add-to-cart-sauce-labs-backpack")
        self.slb_remove = page.locator("#remove-sauce-labs-backpack")
        #add to cart count
        self.addtocart_count = page.locator(".shopping_cart_badge")
        self.cartempty = page.get_by_role("button",name="Cart, empty")
        #add to cart i snot clickable
        self.slbts_addtocart = page.locator("#add-to-cart-sauce-labs-bolt-t-shirt")
        # cart icon
        self.cart_icon = page.locator("#shopping_cart_container")
        #remove button in the your cart page
        self.remove_in_addtocart_page = page.locator("#item_pricebar").filter(
            has_text="Remove")
        # continue-shopping back button in the added item cart page
        self.continue_shopping = page.locator("#continue-shopping")
        #menu icon
        self.menu = page.locator(".bm-burger-button")
        # menu-dynamic catalog
        self.dynamic_catalog = page.locator("#dynamic_catalog_sidebar_link")
        self.slider = page.locator("#dynamic_catalog_slider_link")
        #Dynamic_Catalog_Slider page
        self.Dynamic_Catalog_Slider_title = page.locator(".header_secondary_container")
        #names in dynamic_slider
        self.to_getall_names_in_dynamicslider = page.locator(".dynamic_catalog_card_name")
        #dynamic slider buttons 
        self.slider_buttons = page.locator(".dynamic_catalog_slider_dot")

    def default_cart_should_empty(self):
        expect(self.cartempty).to_be_visible()
        #this is refers to cart icon

    def verify_item_added_to_cart(self):
        expect(self.slb_addtocart).to_be_visible()

        self.slb_addtocart.click()
        expect(self.addtocart_count).to_have_text("1")

    def verify_item_removed_from_cart(self):

        expect(self.slb_remove).to_be_visible()
        
    def verify_click_on_remove(self):
        self.slb_remove.click()
        expect(self.cartempty).to_be_visible()
        expect(self.addtocart_count).to_be_hidden()

    def verify_item_added_to_cart_is_not_clickable(self):
        expect(self.slbts_addtocart).to_be_visible()
        self.slbts_addtocart.click()       
        self.page.wait_for_timeout(1000)
        
        if self.addtocart_count.is_visible():
            expect(self.addtocart_count).to_have_text("1")
            self.cart_icon.click()
            self.slb_remove.click()
            self.page.wait_for_timeout(1000)
            self.continue_shopping.click()
            print("this is done")
        else:
            expect(self.slbts_addtocart).to_be_visible()
            expect(self.cartempty).to_be_visible()
            expect(self.addtocart_count).to_be_hidden()
            print("else condito is executed.")

    def Verify_slider_in_dynamic(self):
        expect(self.menu).to_be_visible()
        self.menu.click()

        expect(self.dynamic_catalog).to_be_visible()
        self.dynamic_catalog.click()
        
        expect(self.slider).to_be_visible()
        self.slider.click()

    def verify_details_in_Dynamic_Catalog_Slider(self):
        expect(self.Dynamic_Catalog_Slider_title).to_have_text("Dynamic Catalog - Slider")
        self.page.wait_for_timeout(2000)

        names = self.to_getall_names_in_dynamicslider.inner_text()
        print(names)
        print(len(names))

        dots_count = self.slider_buttons.count()
        print("dots_count is : ",dots_count)

        dot_names = self.slider_buttons.evaluate_all(
            "(buttons) => buttons.map(button => button.getAttribute('aria-label'))"
        )

        print(dot_names)

        assert len(names) == dots_count
    def verify_automatic_slider(self):
        captured_names = []

        total_slides = self.slider_buttons.count()

        current_name = self.to_getall_names_in_dynamicslider.inner_text()
        captured_names.append(current_name)

        for i in range(total_slides -1):

            expect(self.to_getall_names_in_dynamicslider).not_to_have_text(current_name)

            current_name = self.to_getall_names_in_dynamicslider.inner_text()
            captured_names.append(current_name)

        print("captured slide names:", captured_names)
        print("total slides captured:", len(captured_names))

        assert len(captured_names) == total_slides
        assert len(set(captured_names)) == total_slides

        dot_names = self.slider_buttons.evaluate_all(
            "(buttons) => buttons.map(button => button.getAttribute('aria-label'))"
        )

        dot_names=[name.replace("Show","").strip() for name in dot_names]

        print("dot_names:", dot_names)

        assert set(captured_names) == set(dot_names)











            
