import pytest 
import requests
import allure
from datasets import *
from urls import BASE_URL, LOGIN_ENDPOINT
from message import ERROR_INCORRECT_DATA

class TestLoginUser:

    @allure.title('Успешная авторизация существующего пользователя')
    def test_login_existing_user_success(self, create_user, delete_user):
        payload = new_user_credentials
        user_response = create_user["response"]
        user_text = user_response.json()
        response = requests.post(f'{BASE_URL}/{LOGIN_ENDPOINT}', data=payload)
        login_data = response.json()
        assert response.status_code == 200
        assert login_data["success"] == True
        assert "accessToken" in login_data
        assert "refreshToken" in login_data
        access_token = user_text["accessToken"]
        delete_user(access_token)
    
    @allure.title('Невозможно авторизоваться с неверным email')
    def test_incorrect_login(self, create_user, delete_user):
        user_response = create_user["response"]
        user_text = user_response.json()
        response = requests.post(f'{BASE_URL}/{LOGIN_ENDPOINT}', data=incorrect_email)
        response_text = response.json()
        assert response.status_code == 401
        assert response_text["success"] == False
        assert ERROR_INCORRECT_DATA  in response_text["message"] 
        access_token = user_text["accessToken"]
        delete_user(access_token)

    @allure.title('Невозможно авторизоваться с неверным паролем')
    def test_incorrect_password(self, create_user, delete_user):
        user_response = create_user["response"]
        user_text = user_response.json()
        response = requests.post(f'{BASE_URL}/{LOGIN_ENDPOINT}', data=incorrect_password)
        response_text = response.json()
        assert response.status_code == 401
        assert response_text["success"] == False
        assert ERROR_INCORRECT_DATA in response_text["message"] 
        access_token = user_text["accessToken"]
        delete_user(access_token)
