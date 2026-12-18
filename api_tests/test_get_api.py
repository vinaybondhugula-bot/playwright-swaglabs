#from playwright.sync_api import Page, expect
import requests

def test_get_api():

	url = "https://gorest.co.in/public/v3/users?page[size]=2"
	headers = {
		"email": "shaurya.verma@example.com",
		"name" : "shaurya verma",
		"read_only": True,
		"status": "active"}

	response = requests.get(url)

	response.status_code

	print("status_code:", response.status_code)
	
	user = response.json()
	print("Response type:", type(user))
	print("user is :",user['data'])
	print("keys:", user.keys())
	#print("response text is: ",response.text)


	assert response.status_code == 200
	assert url == "https://gorest.co.in/public/v3/users?page[size]=2"
	assert user['data'][0]['name'] == "Shaurya Verma"
	assert user['data'][0]['status'] == "active"

	assert isinstance(user['data'], list)
	assert len(user['data']) == 2


#pytest api_tests/test_get_api.py -v -s