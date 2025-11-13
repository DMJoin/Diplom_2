import pytest 
import requests
import allure
from urls import BASE_URL, AUTHENTICATION_ENDPOINT
from datasets import *
from message import *

class TestUpdateUserData:

    @allure.title('Успешное изменение данных авторизованного пользователя')
    def test_update_authorized_user_data_success(self, create_user, delete_user):
        payload = updated_user_data
        user_response = create_user["response"]
        user_text = user_response.json()
        access_token = user_text["accessToken"]
        headers = {"Authorization": access_token}
        update_response = requests.patch(f'{BASE_URL}/{AUTHENTICATION_ENDPOINT}', headers=headers, json=payload)
        update_data = update_response.json()
        assert update_response.status_code == 200
        assert update_data["success"] == True
        assert update_data["user"]["name"] == updated_user_data["name"]
        assert update_data["user"]["email"] == updated_user_data["email"]
        delete_user(access_token)

    @allure.title('Невозможно изменить данные для неавторизованного пользователя')
    def test_update_unauthorized_user_data_fails(self):
        update_response = requests.patch(f'{BASE_URL}/{AUTHENTICATION_ENDPOINT}', json=updated_user_data)
        update_data = update_response.json()
        assert update_response.status_code == 401
        assert update_data["success"] == False
        assert update_data["message"] == ERROR_UNAUTORIZED_USER