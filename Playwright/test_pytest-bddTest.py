import pytest
from pytest_bdd import given, when, then, parsers, scenarios

from PageObject.Login import LoginPage
from utils.apiBaseFramework import APIUtils


scenarios("features/orderTransaction.feature")

@pytest.fixture
def shared_data():
    return {}

@given(parsers.parse('place the order item with {userName} and {password}'))
def place_item_order(playwright, userName, password, shared_data):
    user_credentials = {}
    user_credentials["userName"] = userName
    user_credentials["userPassword"] = password
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)
    shared_data["orderId"] = orderId


@given('the user is on landing page')
def user_on_landing_page(browserinstance, shared_data):
    loginPage = LoginPage(browserinstance)
    loginPage.navigate()
    shared_data["loginPage"] = loginPage


@when(parsers.parse('I login to the portal with {userName} and {password}'))
def login_to_portal(userName, password, shared_data):
    loginPage = shared_data["loginPage"]
    dashboardPage = loginPage.login(userName, password)
    shared_data["dashboardPage"] = dashboardPage


@when('navigate to the order page')
def navigate_to_order_page(shared_data):
    dashboardPage = shared_data["dashboardPage"]
    orderHistoryPage = dashboardPage.selectOrdersNavLink()
    shared_data["orderHistoryPage"] = orderHistoryPage

@when('select the orderId')
def select_orderId(shared_data):
    orderId = shared_data["orderId"]
    orderHistoryPage = shared_data["orderHistoryPage"]
    orderDetailsPage = orderHistoryPage.selectOrder(orderId)
    shared_data["orderDetailsPage"] = orderDetailsPage

@then('order message is successfully displayed')
def order_message_success(shared_data):
    orderDetailsPage = shared_data["orderDetailsPage"]
    orderDetailsPage.verifyOrderMessage()