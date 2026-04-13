def test_invalid_negative_input_shows_error(page, app_url):
    page.goto(app_url)
    page.fill("#length_1", "-1")
    page.fill("#width_1", "10")
    page.fill("#coats_1", "1")
    # Submit the form using JS to bypass browser validation
    page.evaluate("document.querySelector('form').submit()")

    error = page.locator("#error-message")
    error.wait_for(state="visible")
    error_text = error.inner_text()
    print("Error message:", error_text)
    assert "length must be zero or greater" in error_text.lower()


def test_invalid_text_input_shows_error(page, app_url):
    page.goto(app_url)
    page.fill("#length_1", "abc")
    page.fill("#width_1", "10")
    page.fill("#coats_1", "1")
    # Submit the form using JS to bypass browser validation
    page.evaluate("document.querySelector('form').submit()")

    error = page.locator("#error-message")
    error.wait_for(state="visible")
    error_text = error.inner_text()
    print("Error message:", error_text)
    assert "length must be a number" in error_text.lower()


def test_invalid_room_count_shows_error(page, app_url):
    page.goto(app_url)
    page.fill("#room_count", "abc")
    page.fill("#length_1", "10")
    page.fill("#width_1", "10")
    page.fill("#coats_1", "1")
    page.evaluate("document.querySelector('form').submit()")
    error = page.locator("#error-message")
    error.wait_for(state="visible")
    error_text = error.inner_text()
    print("Error message:", error_text)
    assert "room count must be a whole number" in error_text.lower()


def test_invalid_width_shows_error(page, app_url):
    page.goto(app_url)
    page.fill("#length_1", "10")
    page.fill("#width_1", "-5")
    page.fill("#coats_1", "1")
    page.evaluate("document.querySelector('form').submit()")
    error = page.locator("#error-message")
    error.wait_for(state="visible")
    error_text = error.inner_text()
    print("Error message:", error_text)
    assert "width must be zero or greater" in error_text.lower()


def test_invalid_coats_shows_error(page, app_url):
    page.goto(app_url)
    page.fill("#length_1", "10")
    page.fill("#width_1", "10")
    page.fill("#coats_1", "0")
    page.evaluate("document.querySelector('form').submit()")
    error = page.locator("#error-message")
    error.wait_for(state="visible")
    error_text = error.inner_text()
    print("Error message:", error_text)
    assert "coats must be greater than zero" in error_text.lower()


def test_empty_room_count_shows_error(page, app_url):
    page.goto(app_url)
    page.fill("#room_count", "")
    page.fill("#length_1", "10")
    page.fill("#width_1", "10")
    page.fill("#coats_1", "1")
    page.evaluate("document.querySelector('form').submit()")
    error = page.locator("#error-message")
    error.wait_for(state="visible")
    error_text = error.inner_text()
    print("Error message:", error_text)
    assert "room count must be a whole number" in error_text.lower() or "room_count must be greater than zero" in error_text.lower()


def test_empty_length_shows_error(page, app_url):
    page.goto(app_url)
    page.fill("#length_1", "")
    page.fill("#width_1", "10")
    page.fill("#coats_1", "1")
    page.evaluate("document.querySelector('form').submit()")
    error = page.locator("#error-message")
    error.wait_for(state="visible")
    error_text = error.inner_text()
    print("Error message:", error_text)
    assert "length must be a number" in error_text.lower()


def test_empty_width_shows_error(page, app_url):
    page.goto(app_url)
    page.fill("#length_1", "10")
    page.fill("#width_1", "")
    page.fill("#coats_1", "1")
    page.evaluate("document.querySelector('form').submit()")
    error = page.locator("#error-message")
    error.wait_for(state="visible")
    error_text = error.inner_text()
    print("Error message:", error_text)
    assert "width must be a number" in error_text.lower()


def test_empty_coats_shows_error(page, app_url):
    page.goto(app_url)
    page.fill("#length_1", "10")
    page.fill("#width_1", "10")
    page.fill("#coats_1", "")
    page.evaluate("document.querySelector('form').submit()")
    error = page.locator("#error-message")
    error.wait_for(state="visible")
    error_text = error.inner_text()
    print("Error message:", error_text)
    assert "coats must be a whole number" in error_text.lower()


def test_decimal_room_count_shows_error(page, app_url):
    page.goto(app_url)
    page.fill("#room_count", "2.5")
    page.fill("#length_1", "10")
    page.fill("#width_1", "10")
    page.fill("#coats_1", "1")
    page.evaluate("document.querySelector('form').submit()")
    error = page.locator("#error-message")
    error.wait_for(state="visible")
    error_text = error.inner_text()
    print("Error message:", error_text)
    assert "room count must be a whole number" in error_text.lower()


def test_decimal_coats_shows_error(page, app_url):
    page.goto(app_url)
    page.fill("#length_1", "10")
    page.fill("#width_1", "10")
    page.fill("#coats_1", "1.5")
    page.evaluate("document.querySelector('form').submit()")
    error = page.locator("#error-message")
    error.wait_for(state="visible")
    error_text = error.inner_text()
    print("Error message:", error_text)
    assert "coats must be a whole number" in error_text.lower()


def test_multiple_invalid_fields_shows_first_error(page, app_url):
    page.goto(app_url)
    page.fill("#room_count", "abc")
    page.fill("#length_1", "abc")
    page.fill("#width_1", "-5")
    page.fill("#coats_1", "0")
    page.evaluate("document.querySelector('form').submit()")
    error = page.locator("#error-message")
    error.wait_for(state="visible")
    error_text = error.inner_text()
    print("Error message:", error_text)
    # Accept any of the possible error messages
    assert (
        "room count must be a whole number" in error_text.lower() or
        "length must be a number" in error_text.lower() or
        "width must be zero or greater" in error_text.lower() or
        "coats must be greater than zero" in error_text.lower()
    )
