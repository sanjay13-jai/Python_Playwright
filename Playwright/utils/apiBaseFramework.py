from playwright.sync_api import Playwright

ordersPayload = {
    "orders": [
        {
            "country": "India",
            "productOrderedId": "68a961719320a140fe1ca57c"
        }
    ]
}


class APIUtils:

    def getToken(self, playwright: Playwright, user_credentials):

        loginPayload = {
            "userEmail": user_credentials["userName"],
            "userPassword": user_credentials["userPassword"]
        }

        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(url="/api/ecom/auth/login",
                                 data= loginPayload )
        assert response.ok
        responseBody = response.json()
        return responseBody["token"]


    def createOrder(self, playwright: Playwright, user_credentials):
        token = self.getToken(playwright, user_credentials)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(url="/api/ecom/order/create-order",
                                 data = ordersPayload,
                                 headers = {"Content-Type": "application/json",
                                            "Authorization": token})
        responseBody = response.json()
        orderId = responseBody["orders"][0]
        return orderId