from playwright.sync_api import Playwright

def test_delete_api(playwright: Playwright, random_created_user):

    user = random_created_user
    print("user created is:", user)
    user_id = user["id"]
    print("User ID:", user_id)


    request = playwright.request.new_context()

    headers = {
        "Authorization": "Bearer gorest_SK1PeDf8K84GFJ4suHZYqiMx9AVb7p8KUcTyCMCEwAp3unYDm",
        "Accept": "application/json"
    }

    delete_url = f"https://gorest.co.in/public/v3/users/{user_id}"

    delete_response = request.delete(
        delete_url,
        headers=headers)

    print(" delete status: ", delete_response.status)

    #delete  successfully deleted user
    assert delete_response.status == 204

    get_response = request.get(delete_url,headers=headers)
    print("Get status after deletion:",get_response.status)

    #GET cannot find the deleted user
    assert get_response.status == 404

    request.dispose()



#pytest api_tests/test_delete.py -v -s