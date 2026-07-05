from config.config import BASE_URL


def test_google(page):

    page.goto(BASE_URL)

    print(page.title())

    assert "inventory" in page.title()