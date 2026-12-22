from playwright.sync_api import Playwright
import csv, time
from jsonschema import validate
from utils.api_helpers import users_taking_from_csv
from config.config import url
from utils.logger import logger


user_schema = {
    "type" : "object",
    "required": [
        "id",
        "name",
        "email",
        "status",
        "read_only",
        "created_at",
        "updated_at"
    ],
    "properties":{
        "id" : {"type": "string"},
        "name" : {
        "type":"string",
        "minLength":1
        },
        "email" : {"type":"string"},
        "status": {
            "type":"string",
            "enum" : ["active", "inactive"]
        },
        "read_only":{"type":"boolean"},
        "created_at":{"type":"string"},
        "updated_at":{"type":"string"}
    }
}

def test_put_api(playwright:Playwright):

    request = playwright.request.new_context()

    try:
        users =users_taking_from_csv("api_tests/test_data/created_users.csv")
        user = users[6]

        user_id = user['id']
        user_name = user['name']
        user_email = user['email']
        user_status = user['status']

        updated_status = "inactive" if user_status == "active" else "active"

        payload = {
            "name": "Updated Divya",
            "email": user_email,
            "status": updated_status
        }

        put_url = f"{url}/{user_id}"
        headers = {
            "Authorization" : "Bearer gorest_SK1PeDf8K84GFJ4suHZYqiMx9AVb7p8KUcTyCMCEwAp3unYDm",
            "Content-Type": "application/json",#fromate we are sending
            "Accept" : "application/json",#formate we are receiving
        }

        response = request.patch(
            put_url,
            data=payload,
            headers=headers)

        logger.info(f" Status code: {response.status}")
        logger.info(f" Response body: {response.text()}")

        user1 = response.json()
        print("updated user details:", user1)

        logger.info(f"Returned name: {user1['name']}")
        logger.info(f"Returned email: {user1['email']}")
        logger.info(f"Returned status: {user1['status']}")

        #This is for testing.
        #assert user1['name'] == "Wrong Name"
        
        assert response.status == 200

        #schema valiadtion
        validate(instance=user1, schema=user_schema)
        print("Patch response schema validation passed!")

        get_url = f"{url}/{user_id}"

        get_response = request.get(
            get_url,
            headers = headers)

        get_user = get_response.json()
        print("getuser:",get_user)

        validate(instance=get_user, schema = user_schema)
        print("validation done for the get user as well!")

        assert get_user['id'] == user1['id']
        assert get_user['name'] == "Updated Divya"
        assert get_user['status'] == user1['status']

        assert get_response.status == 200

    finally:
        request.dispose()

def test_patch_invalid_token(playwright:Playwright):

    request = playwright.request.new_context()

    try:
        users = users_taking_from_csv("api_tests/test_data/created_users.csv")
        user = users[6]

        user_id = user["id"]

        user_url = f"{url}/{user_id}"

        headers = {
            "Authorization": "Bearer invalid_token",
            "Accept": "application/json"
        }

        payload = {
            "name": "Authentication Test"
        }

        response = request.patch(
            user_url,
            data=payload,
            headers=headers
        )

        print("invalid_token:", response.status)

        assert response.status == 401

    finally:
        request.dispose()

def test_patch_missing_token(playwright: Playwright):
    request = playwright.request.new_context()

    try:
        users = users_taking_from_csv("api_tests/test_data/created_users.csv")
        user = users[6]

        user_id = user["id"]

        start_time = time.perf_counter()
        user_url = f"{url}/{user_id}"

        headers = {
            "Accept": "application/json"
        }

        payload = {
            "name": "Authentication Test"
        }

        response = request.patch(
            user_url,
            data=payload,
            headers=headers
        )

        print("Missing toke:", response.status)

        assert response.status == 401

        end_time = time.perf_counter()
        response_time = (end_time - start_time) * 1000
        print("response time", response_time, "ms")

        # above is response time
        #this is define performance threshold 
        assert response_time < 3000

    finally:
        request.dispose()

def test_missing_name_value_validation(playwright:Playwright):
    request = playwright.request.new_context()

    try:
        users = users_taking_from_csv("api_tests/test_data/created_users.csv")
        user = users[6]

        user_id = user["id"]

        user_url = f"{url}/{user_id}"

        headers = {
            "Authorization" : "Bearer gorest_SK1PeDf8K84GFJ4suHZYqiMx9AVb7p8KUcTyCMCEwAp3unYDm",
            "Accept": "application/json"
        }

        payload = {
            "name": ""
        }

        response = request.patch(
            user_url,
            data=payload,
            headers=headers
        )

        user1 = response.json()
        print("updated user details:", user1)
        
        if not payload['name']:
            print("user name is:", payload['name'])
            assert response.status == 422
        
        elif len(payload['name']) >= 1:
            print("val is grtr thean 1 is:", payload['name'])
            assert response.status == 200

    finally:
        request.dispose()

def test_missing_email_value_validation(playwright:Playwright):
    request = playwright.request.new_context()

    try:
        users = users_taking_from_csv("api_tests/test_data/created_users.csv")
        user = users[6]

        user_id = user["id"]

        user_url = f"{url}/{user_id}"

        headers = {
            "Authorization" : "Bearer gorest_SK1PeDf8K84GFJ4suHZYqiMx9AVb7p8KUcTyCMCEwAp3unYDm",
            "Accept": "application/json"
        }

        payload = {
            "email": "shaurya_a40952d9@example.com"
        }

        response = request.patch(
            user_url,
            data=payload,
            headers=headers
        )

        user1 = response.json()
        print("updated user details:", user1)
        print("response status is:", response.status)

        if response.status == 409:
            print("user email is already exists:", payload['email'])
            assert user1['code'] == 'conflict'
        
        elif response.status == 200:
            print("email update Successful:", payload['email'])
        else:
            assert False, f"Unexpected status: {response.status}"

    finally:
        request.dispose()



#pytest api_tests/test_put_api.py -v -s






