import json
import pytest
from playwright.sync_api import Playwright
from PageObject.Login import LoginPage
from utils.apiBaseFramework import APIUtils

# pytest --browser_name chrome -n 3 --html=report.html --tracing on

#convert json to python object
with open("data/credentials.json") as f:
    test_data = json.load(f)
    print(test_data)
    user_credential_list = test_data["user_credentials"]

#using pytest access the user credentials
@pytest.mark.parametrize('user_credentials', user_credential_list)
def test_e2e_web_api(playwright: Playwright, user_credentials, browserinstance):
    userName = user_credentials["userName"]
    password = user_credentials["userPassword"]

    # Create order -> orderId
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)

    #login
    loginPage = LoginPage(browserinstance)
    loginPage.navigate()
    dashboardPage = loginPage.login(userName, password)

    #click order link in dashboard
    orderHistoryPage = dashboardPage.selectOrdersNavLink()

    #select the order in order history page
    orderDetailsPage = orderHistoryPage.selectOrder(orderId)

    # get text in order details page
    orderDetailsPage.verifyOrderMessage()
