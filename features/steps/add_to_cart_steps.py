import time

from behave import given, when, then
from selenium import webdriver
from pages.home_page import HomePage

@given("user opens home page")
def step_impl(context):
    context.driver = webdriver.Chrome()
    context.driver.get("https://academybugs.com/find-bugs/")
    context.home = HomePage(context.driver)

@when("user adds product to cart from home page")
def step_impl(context):
    context.home.add_to_cart()
    time.sleep(5)

@then("View cart button becomes visible")
def step_impl(context):
    assert context.home.view_cart_is_visible()
    context.driver.quit()
