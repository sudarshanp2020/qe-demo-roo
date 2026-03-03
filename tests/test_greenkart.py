"""
Comprehensive Python Playwright test cases for GreenKart e-commerce website.
URL: https://rahulshettyacademy.com/seleniumPractise/#/

Test Coverage:
- Homepage verification
- Search functionality  
- Product catalog
- Add to cart
- Cart management
- Checkout process
"""

import pytest
from playwright.sync_api import Page, expect


class TestGreenKartHomepage:
    """Test cases for GreenKart homepage functionality."""

    @pytest.fixture(autouse=True)
    def setup(self, page: Page):
        """Navigate to homepage before each test."""
        page.goto("https://rahulshettyacademy.com/seleniumPractise/#/")
        page.wait_for_load_state("networkidle")
        yield page

    def test_homepage_loads_successfully(self, page: Page):
        """Verify that the homepage loads with correct title and main elements."""
        expect(page).to_have_title("GreenKart - veg and fruits kart")
        expect(page.locator("text=GREENKART")).to_be_visible()
        expect(page.get_by_role("searchbox")).to_be_visible()
        expect(page.get_by_role("link", name="Cart")).to_be_visible()

    def test_product_catalog_displays_correctly(self, page: Page):
        """Verify that products are displayed with all required information."""
        page.wait_for_selector("h4.product-name", timeout=5000)
        products = page.locator("h4.product-name").all()
        assert len(products) > 0, "No products found on the page"
        
        first_product = page.locator(".product").first
        expect(first_product.locator("img")).to_be_visible()
        expect(first_product.locator("h4")).to_be_visible()
        expect(first_product.get_by_role("button", name="ADD TO CART")).to_be_visible()


class TestSearchFunctionality:
    """Test cases for search functionality."""

    @pytest.fixture(autouse=True)
    def setup(self, page: Page):
        """Navigate to homepage before each test."""
        page.goto("https://rahulshettyacademy.com/seleniumPractise/#/")
        page.wait_for_load_state("networkidle")
        yield page

    def test_search_filters_products_by_keyword(self, page: Page):
        """Verify that search filters products correctly."""
        search_box = page.get_by_role("searchbox")
        search_box.fill("tom")
        page.wait_for_timeout(500)
        
        products = page.locator("h4.product-name").all()
        assert len(products) == 1, f"Expected 1 product, found {len(products)}"
        
        product_name = page.locator("h4.product-name").first.text_content()
        assert "Tomato" in product_name

    def test_search_with_multiple_results(self, page: Page):
        """Verify search with keyword that returns multiple results."""
        page.get_by_role("searchbox").fill("berry")
        page.wait_for_timeout(500)
        
        products = page.locator("h4.product-name").all()
        assert len(products) >= 2, f"Expected at least 2 products, found {len(products)}"

    def test_search_with_no_results(self, page: Page):
        """Verify search behavior when no products match."""
        page.get_by_role("searchbox").fill("xyz123notfound")
        page.wait_for_timeout(500)
        
        products = page.locator("h4.product-name").all()
        assert len(products) == 0, f"Expected 0 products, found {len(products)}"

    def test_clear_search_shows_all_products(self, page: Page):
        """Verify that clearing search shows all products again."""
        initial_count = len(page.locator("h4.product-name").all())
        
        search_box = page.get_by_role("searchbox")
        search_box.fill("tom")
        page.wait_for_timeout(500)
        
        filtered_count = len(page.locator("h4.product-name").all())
        assert filtered_count < initial_count
        
        search_box.fill("")
        page.wait_for_timeout(500)
        
        final_count = len(page.locator("h4.product-name").all())
        assert final_count == initial_count


class TestAddToCart:
    """Test cases for add to cart functionality."""

    @pytest.fixture(autouse=True)
    def setup(self, page: Page):
        """Navigate to homepage before each test."""
        page.goto("https://rahulshettyacademy.com/seleniumPractise/#/")
        page.wait_for_load_state("networkidle")
        yield page

    def test_add_single_item_to_cart(self, page: Page):
        """Verify adding a single item to cart."""
        search_box = page.get_by_role("searchbox")
        search_box.fill("tom")
        page.wait_for_timeout(500)
        
        page.get_by_role("button", name="ADD TO CART").first.click()
        
        cart_badge = page.locator(".cart-info .cart-item")
        expect(cart_badge).to_have_text("1")

    def test_add_multiple_items_to_cart(self, page: Page):
        """Verify adding multiple different items to cart."""
        page.locator(".product").first.get_by_role("button", name="ADD TO CART").click()
        page.wait_for_timeout(300)
        
        page.locator(".product").nth(1).get_by_role("button", name="ADD TO CART").click()
        page.wait_for_timeout(300)
        
        cart_badge = page.locator(".cart-info .cart-item")
        expect(cart_badge).to_have_text("2")

    def test_cart_icon_updates_correctly(self, page: Page):
        """Verify cart icon displays correct count."""
        products = page.locator(".product").all()
        
        for i in range(min(3, len(products))):
            products[i].get_by_role("button", name="ADD TO CART").click()
            page.wait_for_timeout(300)
            
            cart_badge = page.locator(".cart-info .cart-item")
            expect(cart_badge).to_have_text(str(i + 1))


class TestCartPage:
    """Test cases for cart page functionality."""

    @pytest.fixture(autouse=True)
    def setup(self, page: Page):
        """Navigate to homepage and add item to cart before each test."""
        page.goto("https://rahulshettyacademy.com/seleniumPractise/#/")
        page.wait_for_load_state("networkidle")
        
        search_box = page.get_by_role("searchbox")
        search_box.fill("tom")
        page.wait_for_timeout(500)
        
        page.get_by_role("button", name="ADD TO CART").first.click()
        page.wait_for_timeout(500)
        yield page

    def test_navigate_to_cart_page(self, page: Page):
        """Verify navigation to cart page."""
        page.get_by_role("link", name="Cart").click()
        page.wait_for_timeout(500)
        
        page.get_by_role("button", name="PROCEED TO CHECKOUT").click()
        page.wait_for_timeout(1000)
        
        assert "#/cart" in page.url

    def test_cart_displays_added_items(self, page: Page):
        """Verify cart page displays items that were added."""
        page.get_by_role("link", name="Cart").click()
        page.wait_for_timeout(500)
        page.get_by_role("button", name="PROCEED TO CHECKOUT").click()
        page.wait_for_timeout(1000)
        
        # Verify Tomato is in the cart table
        cart_table = page.locator("table")
        expect(cart_table).to_contain_text("Tomato")

    def test_cart_shows_correct_price_and_quantity(self, page: Page):
        """Verify cart shows correct price and quantity."""
        page.get_by_role("link", name="Cart").click()
        page.wait_for_timeout(500)
        page.get_by_role("button", name="PROCEED TO CHECKOUT").click()
        page.wait_for_timeout(1000)
        
        # Verify quantity is 1
        quantity_cell = page.locator("tbody tr").first.locator("td").nth(2)
        expect(quantity_cell).to_contain_text("1")
        
        # Verify price is displayed
        price_cell = page.locator("tbody tr").first.locator("td").nth(3)
        expect(price_cell).to_contain_text("16")

    def test_cart_total_calculation(self, page: Page):
        """Verify cart total is calculated correctly."""
        page.get_by_role("link", name="Cart").click()
        page.wait_for_timeout(500)
        page.get_by_role("button", name="PROCEED TO CHECKOUT").click()
        page.wait_for_timeout(1000)
        
        # Verify item count
        expect(page.locator("text=No. of Items : 1")).to_be_visible()
        
        # Verify total amount
        expect(page.locator("text=Total Amount :")).to_be_visible()

    def test_promo_code_section_exists(self, page: Page):
        """Verify promo code section is present."""
        page.get_by_role("link", name="Cart").click()
        page.wait_for_timeout(500)
        page.get_by_role("button", name="PROCEED TO CHECKOUT").click()
        page.wait_for_timeout(1000)
        
        # Verify promo code input and apply button
        promo_input = page.get_by_placeholder("Enter promo code")
        expect(promo_input).to_be_visible()
        
        apply_button = page.get_by_role("button", name="Apply")
        expect(apply_button).to_be_visible()

    def test_place_order_button_exists(self, page: Page):
        """Verify place order button is present and clickable."""
        page.get_by_role("link", name="Cart").click()
        page.wait_for_timeout(500)
        page.get_by_role("button", name="PROCEED TO CHECKOUT").click()
        page.wait_for_timeout(1000)
        
        place_order_button = page.get_by_role("button", name="Place Order")
        expect(place_order_button).to_be_visible()
        expect(place_order_button).to_be_enabled()


class TestEndToEndWorkflow:
    """End-to-end test scenarios."""

    def test_complete_purchase_flow(self, page: Page):
        """Test complete flow from search to checkout."""
        # Navigate to homepage
        page.goto("https://rahulshettyacademy.com/seleniumPractise/#/")
        page.wait_for_load_state("networkidle")
        
        # Search for product
        page.get_by_role("searchbox").fill("tom")
        page.wait_for_timeout(500)
        
        # Add to cart
        page.get_by_role("button", name="ADD TO CART").first.click()
        page.wait_for_timeout(500)
        
        # Verify cart badge
        cart_badge = page.locator(".cart-info .cart-item")
        expect(cart_badge).to_have_text("1")
        
        # Go to cart
        page.get_by_role("link", name="Cart").click()
        page.wait_for_timeout(500)
        page.get_by_role("button", name="PROCEED TO CHECKOUT").click()
        page.wait_for_timeout(1000)
        
        # Verify on cart page
        assert "#/cart" in page.url
        
        # Verify item in cart
        expect(page.locator("table")).to_contain_text("Tomato")
        
        # Verify place order button
        expect(page.get_by_role("button", name="Place Order")).to_be_visible()

    def test_add_multiple_products_and_checkout(self, page: Page):
        """Test adding multiple products and proceeding to checkout."""
        page.goto("https://rahulshettyacademy.com/seleniumPractise/#/")
        page.wait_for_load_state("networkidle")
        
        # Add three different products
        products = page.locator(".product").all()
        for i in range(min(3, len(products))):
            products[i].get_by_role("button", name="ADD TO CART").click()
            page.wait_for_timeout(300)
        
        # Verify cart badge shows 3
        cart_badge = page.locator(".cart-info .cart-item")
        expect(cart_badge).to_have_text("3")
        
        # Navigate to cart
        page.get_by_role("link", name="Cart").click()
        page.wait_for_timeout(500)
        page.get_by_role("button", name="PROCEED TO CHECKOUT").click()
        page.wait_for_timeout(1000)
        
        # Verify 3 items in cart
        expect(page.locator("text=No. of Items : 3")).to_be_visible()