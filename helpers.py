import uuid

import allure
import requests

import urls


@allure.step('Создать пользователя через API')
def create_user():
    user = {
        'email': f'ui_{uuid.uuid4().hex[:12]}@yandex.ru',
        'password': uuid.uuid4().hex[:10],
        'name': 'UiTester',
    }
    response = requests.post(urls.API_REGISTER, json=user, timeout=15)
    response.raise_for_status()
    user['token'] = response.json()['accessToken']
    return user


@allure.step('Удалить пользователя через API')
def delete_user(user):
    requests.delete(urls.API_USER, headers={'Authorization': user['token']}, timeout=15)
    