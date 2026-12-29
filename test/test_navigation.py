import re
from playwright.sync_api import Page, expect

#Page URL
BASE_URL = "https://practicesoftwaretesting.com/"

#Page Title
PAGE_TITLE = re.compile("Practice Software Testing")

#Navigation locators
NAV_HOME = '[data-test="nav-home"]'
NAV_CATEGORIES = '[data-test="nav-categories"]'
NAV_CONTACT = '[data-test="nav-contact"]'
NAV_SIGN_IN = '[data-test="nav-sign-in"]'
NAV_HAND_TOOLS = '[data-test="nav-hand-tools"]'
NAV_POWER_TOOLS = '[data-test="nav-power-tools"]'

#Homepage locators
SEARCH_QUERY = "#search-query"
SEARCH_SUBMIT = '[data-test="search-submit"]'
NO_RESULTS = '[data-test="no-results"]'
NO_RESULTS_MESSAGE = "//div[text()='There are no products found.']"

#Login page locators
EMAIL_FIELD = "#email"
PASSWORD_FIELD = "#password"
LOGIN_SUBMIT = '[data-test="login-submit"]'

#Login error message locators
EMAIL_ERROR_MESSAGE = "#email-error"
PASSWORD_ERROR_MESSAGE = "#password-error"

#Form locators

CONTACT_FORM = "form"

#Product locators

PRODUCT_HAMMER = "//h5[contains(text(),'Hammer')]"
PRODUCT_COMBINATION_PLIERS = "//h5[contains(text(),'Combination Pliers')]"
PRODUCT_BOLT_CUTTERS = "//h5[contains(text(),'Bolt Cutters')]"

COMBINATION_PLIERS_TITLE = "//h1[contains(text(),'Combination Pliers')]"
BOLT_CUTTERS_TITLE = "//h1[contains(text(),'Bolt Cutters')]"
PAGE_TITLE_CATEGORY = '[data-test="page-title"]'
UNIT_PRICE = '[data-test="unit-price"]'
ADD_TO_CART = '[data-test="add-to-cart"]'
CART_QUANTITY = '[data-test="cart-quantity"]'


# TC-001: Verify homepage is successfully loaded
def test_homepage_loads(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title(PAGE_TITLE)
    expect(page.locator(SEARCH_QUERY)).to_be_visible()

# TC-002: Verify main navigation elements
def test_main_navigation_elements(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title(PAGE_TITLE)
    expect(page.locator(NAV_HOME)).to_be_visible()
    expect(page.locator(NAV_CATEGORIES)).to_be_visible()
    expect(page.locator(NAV_CONTACT)).to_be_visible()
    expect(page.locator(NAV_SIGN_IN)).to_be_visible()

# TC-003: Verify navigation to Contact page
def test_navigation_to_contact_page(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title(PAGE_TITLE)
    page.locator(NAV_CONTACT).click()
    expect(page).to_have_url(re.compile(r"/contact"))
    expect(page.locator(CONTACT_FORM)).to_be_visible()

# TC-004: Verify navigation to Sign In page
def test_navigation_to_sign_in_page(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title(PAGE_TITLE)
    page.locator(NAV_SIGN_IN).click()
    expect(page).to_have_url(re.compile(r"/auth/login"))
    expect(page.locator(EMAIL_FIELD)).to_be_visible()
    expect(page.locator(PASSWORD_FIELD)).to_be_visible()
    expect(page.locator(LOGIN_SUBMIT)).to_be_visible()

# TC-005: Verify Categories dropdown
def test_categories_dropdown(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title(PAGE_TITLE)
    page.locator(NAV_CATEGORIES).click()
    expect(page.locator(NAV_HAND_TOOLS)).to_be_visible()
    expect(page.locator(NAV_POWER_TOOLS)).to_be_visible()
    page.locator(NAV_HAND_TOOLS).click()
    expect(page.locator(PAGE_TITLE_CATEGORY)).to_have_text("Category: Hand Tools")

# TC-006: Verify product search functionality
def test_product_search_functionality(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title(PAGE_TITLE)
    page.locator(SEARCH_QUERY).fill("Hammer")
    page.locator(SEARCH_SUBMIT).click()
    expect(page.locator(PRODUCT_HAMMER).first).to_be_visible()

# TC-007: Verify navigation to product details 
def test_navigation_to_product_details(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title(PAGE_TITLE)
    page.locator(PRODUCT_COMBINATION_PLIERS).click()
    expect(page.locator(COMBINATION_PLIERS_TITLE)).to_be_visible()
    expect(page.locator(UNIT_PRICE)).to_be_visible()
    expect(page.locator(ADD_TO_CART)).to_be_visible()

# TC-008: Verify navigation back to homepage
def test_navigation_back_to_homepage(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title(PAGE_TITLE)
    page.locator(NAV_CONTACT).click()
    page.locator(NAV_HOME).click()
    expect(page).to_have_url(BASE_URL)
    expect(page.locator(SEARCH_QUERY)).to_be_visible()

# TC-009: Search for a nonexistent product and validate empty results.
def test_search_nonexistent_product(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title(PAGE_TITLE)
    page.locator(SEARCH_QUERY).fill("Pako")
    page.locator(SEARCH_SUBMIT).click()
    expect(page.locator(NO_RESULTS_MESSAGE)).to_be_visible()
    #expect(page.locator(NO_RESULTS)).to_be_visible()

# TC-010: Submit an empty login form and validate mandatory field messages.
def test_empty_login_form_submission(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title(PAGE_TITLE)
    page.locator(NAV_SIGN_IN).click()
    page.locator(LOGIN_SUBMIT).click()
    expect(page.locator(EMAIL_ERROR_MESSAGE)).to_be_visible()
    expect(page.locator(PASSWORD_ERROR_MESSAGE)).to_be_visible()

# TC-011: Capture a product name dynamically and validate it on the details page.
def test_navigation_to_product_details_and_validate(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title(PAGE_TITLE)
    page.locator(PRODUCT_BOLT_CUTTERS).click()
    expect(page.locator(BOLT_CUTTERS_TITLE)).to_be_visible()

# TC-012: Add a product to the cart and validate cart quantity.
def test_navigation_to_product_details_and_add_to_cart(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title(PAGE_TITLE)
    page.locator(PRODUCT_BOLT_CUTTERS).click()
    page.locator(ADD_TO_CART).click()
    expect(page.locator(CART_QUANTITY)).to_have_text("1")
