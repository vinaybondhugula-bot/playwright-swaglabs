from playwright.sync_api import Playwright, expect
#import expect, pytest

def test_session_handle(playwright:Playwright):

	request = playwright.request.new_context()

	try:
		base_url = "https://sqatools.in/wp-json/sqa-api/v1"

		get_url = f"{base_url}/auth-lab/session/profile"

		response = request.get(get_url)

		print("response is:", response.json())
		print("status:", response.status)

		#before login we get this 401
		assert response.status == 401

		login_url = f"{base_url}/auth-lab/session/login"

		payload = {
			"username":"viewer",
			"password":"viewer@123"
		}

		post_response = request.post(
			login_url,
			data=payload)

		print("post resposne:", post_response.status)
		print("post status:", post_response.json())
		print("post body:", post_response.body())
		print("Body:", post_response.text())

		profile_url = f"{base_url}/auth-lab/session/profile"

		profile_response = request.get(
			profile_url)

		print("profile get status:", profile_response.status)
		print("profile response",profile_response.json())

		assert profile_response.status == 200

		logout_url = f"{base_url}/auth-lab/session/logout"

		logout_response = request.post(logout_url)

		print("logout get status:", logout_response.status)
		print("logout response",logout_response.text())

		profile_response = request.get(profile_url)

		print("Profile status after logout:", profile_response.status)
		print("Profile response:", profile_response.text())

		assert profile_response.status == 401

	finally:
		request.dispose()


#pytest api_tests/test_session_handling.py -v -s
