from playwright.sync_api import Playwright, expect
from utils.logger import logger
import pytest

def test_get_api(playwright:Playwright):

	request = playwright.request.new_context()
	try:
		url = "https://gorest.co.in/public/v3/users?page[size]=2"
		headers = {
			"email": "shaurya.verma@example.com",
			"name" : "shaurya verma",
			"read_only": True,
			"status": "active"}

		response = request.get(url)

		logger.info("========== GET API TEST STARTED ==========")
		logger.info(f"status_code:{response.status}")
		logger.info("========== GET API TEST COMPLETED ==========")

		if response.status == 400:
			logger.error(f"Bad request: {response.text()}")
			pytest.fail("get api returned 400-")
		else:
			user = response.json()
		
		print("user is :",user['data'])
		print("Response type:", type(user))
		print("keys:", user.keys())
		#print("response text is: ",response.text)


		assert response.status == 200
		assert url == "https://gorest.co.in/public/v3/users?page[size]=2"
		assert user['data'][0]['name'] == "Shaurya Verma"
		assert user['data'][0]['status'] == "active"

		assert isinstance(user['data'], list)
		assert len(user['data']) == 2

		logger.warning("Something unexpected happened")
		logger.error("API request failed")
	except Exception as e:
		logger.exception(f"get api test failed:{e}")
		raise
	finally:
		request.dispose()



#pytest api_tests/test_get_api.py -v -s






