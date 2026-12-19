from playwright.sync_api import Playwright
import csv, pytest, uuid

def users_creat_through_csv(filepath):
	with open(filepath, mode='r', encoding = 'utf-8') as f:
		return list(csv.DictReader(f))

def add_created_users_in_csv(filepath, user):
    with open(filepath, mode="a", newline="", encoding="utf-8") as f:
        fieldnames = ["id", "name", "email", "status"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        if f.tell() == 0:
            writer.writeheader()

        user = {key: user[key] for key in fieldnames}
        writer.writerow(user)

@pytest.mark.parametrize(
	"user_data",
	users_creat_through_csv("api_tests/gorest_test_users.csv"),
	ids=lambda user:user['name'])

def test_post_api(playwright:Playwright, user_data):

	request = playwright.request.new_context()
	try:

		unique_email = f"shaurya_{uuid.uuid4().hex[:8]}@example.com"
		print("unique email is :",unique_email)
		url = "https://gorest.co.in/public/v3/users"

		payload = {
			"name": user_data["name"],
		    "email": unique_email,
		    "status": user_data["status"]
	    }
		headers = {
			"Authorization" : "Bearer gorest_SK1PeDf8K84GFJ4suHZYqiMx9AVb7p8KUcTyCMCEwAp3unYDm",
			"Accept" : "application/json"
		}

		# POST - Create user
		response = request.post(
			url,
			data = payload,
			headers=headers,
			)

		print("status response:", response.status)

		
		if response.status == 201:
			print("New user created successfully")

		elif response.status == 409:
			print("user is already exists")
			return

		else:
			print("unexpeected response:", response.status)
			print(response.text())
			assert response.status == 201

		assert response.status == 201

		user = response.json()
		print("user type", type(user))
		print("user:",user)

		#users are uploaded in csv
		add_created_users_in_csv("api_tests/created_users.csv", user)


		# extract newly created users.
		user_id = user['id']
		user_name = user['name']
		user_email = user['email']
		user_status = user['status']
		print("user id is:",user_id)
		print("user name is:",user_name)
		print("user email is:",user_email)

		#Get - retrieve the same user
		get_url = f"https://gorest.co.in/public/v3/users/{user_id}"

		get_response = request.get(get_url,headers=headers)
		
		print("Get status:", get_response.status)
		assert get_response.status == 200

		get_user = get_response.json()
		print("get_response", get_user)

		# verify post and get data
		assert get_user['id'] == user_id
		assert get_user['name'] == user_name
		assert get_user['email'] == user_email
		assert get_user['status'] == user_status

		print("post and get verification successfull!")


	finally:
		request.dispose()




#pytest api_tests/test_post_api.py -v -s






