def test_valid_single_room_flow(page, app_url):
    page.goto(app_url)
    page.fill("#length_1", "10")
    page.fill("#width_1", "12")
    page.fill("#coats_1", "2")
    page.click("#calculate")

    result = page.locator("#result-output")
    result.wait_for(state="visible")
    assert "24.0 liters" in result.inner_text()
