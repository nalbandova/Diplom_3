# Diplom_3: UI-тесты Stellar Burgers

Page Object, Selenium, pytest, Allure. Браузеры: Chrome и Firefox.

- `pages/` — страницы, `locators/` — локаторы, `tests/` — тесты
- `conftest.py` — фикстуры, `helpers.py` — создание и удаление пользователя

```
pip install -r requirements.txt
pytest -v --alluredir=allure_results
allure generate allure_results -o allure_report --clean
allure open allure_report
```
