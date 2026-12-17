from pages_swag.login_page import Login_Page
from pages_swag.add_to_cart_page import Add_To_Cart
import pytest


def test_add_to_cart(swaglab_page):

    login_page = Login_Page(swaglab_page)
    login_page.fill_username_password("error_user","secret_sauce")
    login_page.click_login()
    login_page.verify_page_title()

    #verify cart 
    add_to_cart = Add_To_Cart(swaglab_page)

    add_to_cart.default_cart_should_empty()

    #verify added to cart
    add_to_cart.verify_item_added_to_cart()

    #verify_item_removed_from_cart
    #add_to_cart.verify_item_removed_from_cart()

    #verify_click_on_remove
    #add_to_cart.verify_click_on_remove()

    #verify_item_added_to_cart_is_not_clickable
    add_to_cart.verify_item_added_to_cart_is_not_clickable()

    #Dynamic Catalog - Slider
    add_to_cart.Verify_slider_in_dynamic()
    #add_to_cart.verify_details_in_Dynamic_Catalog_Slider()
    add_to_cart.verify_automatic_slider()

    #logout user
    login_page.verify_user_logout()


def test_add_to_cart_workign_in_both_users(swaglab_page):
    
    users = [
        ("standard_user", "secret_sauce",True),
        ("error_user", "secret_sauce",False)]
    for username, password, expected_click in users:
        login_page = Login_Page(swaglab_page)
        login_page.fill_username_password(username, password)
        login_page.click_login()

        add_to_cart = Add_To_Cart(swaglab_page)
        if expected_click:
            add_to_cart.verify_item_added_to_cart()
            add_to_cart.verify_item_removed_from_cart()
            add_to_cart.verify_click_on_remove()
            login_page.verify_user_logout()
        else:
            add_to_cart.verify_item_added_to_cart_is_not_clickable()
            login_page.verify_user_logout()






#pytest tests_swag/test_add_to_cart.py -v -s