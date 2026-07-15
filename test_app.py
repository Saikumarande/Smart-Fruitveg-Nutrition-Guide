from app import app


def test_home_page_renders():
    client = app.test_client()
    response = client.get('/')
    assert response.status_code == 200
    assert b'Smart Fruit and Vegetable Nutrition Guide' in response.data
    assert b'Search fruits or vegetables by name, nutrient, or benefit' in response.data
    assert b'Compare' in response.data
    assert b'Apricots' in response.data
