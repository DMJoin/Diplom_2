import pytest 
import requests
import allure
from urls import BASE_URL, REGISTER_ENDPOINT
from datasets import *
from message import ERROR_DUPLICATE_LOGIN, ERROR_INSUFFICIENT_DATA

class TestCreateUser:
    @allure.title('Успешное создание нового пользователя')
    def test_create_user_succes(self, delete_user):
        
        payload = new_user_credentials
        response = requests.post(f'{BASE_URL}/{REGISTER_ENDPOINT}', data=payload)
        response_text = response.json()
        assert response.status_code == 200
        assert response_text["success"] == True
        assert "accessToken" in response_text
        assert "refreshToken" in response_text
        access_token = response_text["accessToken"]
        delete_user(access_token)
    
    @allure.title('Невозможно создать уже существующего пользователя')    
    def test_create_duplicate_user_fails(self, create_user, delete_user):

        payload = new_user_credentials
        first_user_response = create_user["response"]
        first_user_text = first_user_response.json()
        response = requests.post(f'{BASE_URL}/{REGISTER_ENDPOINT}', data=payload)
        response_text = response.json()
        assert response.status_code == 403
        assert response_text["success"] == False
        assert ERROR_DUPLICATE_LOGIN in response_text["message"]
        access_token = first_user_text["accessToken"]
        delete_user(access_token)
  

    @allure.title('Невозможно создать пользователя без обязательных полей')
    @pytest.mark.parametrize('empty_field', empty_authorization_fields)
    def test_create_courier_with_empty_field_fails(self, empty_field):
        payload = empty_field
        response = requests.post(f'{BASE_URL}/{REGISTER_ENDPOINT}', data=payload)
        assert response.status_code == 403
        assert ERROR_INSUFFICIENT_DATA in response.json()["message"]

