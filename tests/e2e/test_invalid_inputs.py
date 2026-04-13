def test_invalid_negative_input_shows_error(page, app_url):
    page.goto(app_url)
    page.fill("#length_1", "-1")
    page.fill("#width_1", "10")
    page.fill("#coats_1", "1")
    page.click("#calculate")

    error = page.locator("#error-message")
    error.wait_for(state="visible")
    assert "length must be zero or greater" in error.inner_text().lower()


def test_invalid_text_input_shows_error(page, app_url):
    page.goto(app_url)
    page.fill("#length_1", "abc")
    page.fill("#width_1", "10")
    page.fill("#coats_1", "1")
    page.click("#calculate")

    error = page.locator("#error-message")
    error.wait_for(state="visible")
    assert "length must be a number" in error.inner_text().lower()
