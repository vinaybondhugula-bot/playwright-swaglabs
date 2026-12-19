from playwright.sync_api import Playwright
import csv

def users_taking_from_csv(filepath):
	with open(filepath, mode='r', encoding = 'utf-8') as f:
		return list(csv.DictReader(f))

def test_put_api(playwright:Playwright):

	request = playwright.request.new_context()

	try:
		users =users_taking_from_csv("api_tests/created_users.csv")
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

		put_url = f"https://gorest.co.in/public/v3/users/{user_id}"
		headers = {
			"Authorization" : "Bearer gorest_SK1PeDf8K84GFJ4suHZYqiMx9AVb7p8KUcTyCMCEwAp3unYDm",
			"Accept" : "application/json",
		}
		response = request.patch(
			put_url,
			data=payload,
			headers=headers)

		assert response.status == 200

		user1 = response.json()
		print("updated user details:", user1)

		get_url = f"https://gorest.co.in/public/v3/users/{user_id}"

		get_response = request.get(
			get_url,
			headers = headers)

		get_user = get_response.json()
		print("getuser:",get_user)

		assert get_user['id'] == user1['id']
		assert get_user['name'] == "Updated Divya"
		assert get_user['status'] == user1['status']

		assert get_response.status == 200

	finally:
		request.dispose()




#pytest api_tests/test_put_api.py -v -s






