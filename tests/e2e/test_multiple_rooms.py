def test_multiple_room_entries(page, app_url):
    page.goto(app_url)
    page.fill("#room_count", "2")
    page.click("#generate-rooms")

    page.fill("#length_1", "10")
    page.fill("#width_1", "10")
    page.fill("#coats_1", "1")

    page.fill("#length_2", "5")
    page.fill("#width_2", "4")
    page.fill("#coats_2", "2")

    page.click("#calculate")

    result = page.locator("#result-output")
    result.wait_for(state="visible")
    assert "14.0 liters" in result.inner_text()
