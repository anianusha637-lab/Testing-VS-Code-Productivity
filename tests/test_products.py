import pytest
from fastapi.testclient import TestClient
import main

@pytest.fixture(autouse=True)
def reset_store():
    main.products.clear()
    main.next_id = 1

@pytest.fixture
def client():
    return TestClient(main.app)

VALID = {'name': 'Keyboard', 'price': 499.0, 'quantity': 5}

def test_create_valid_product(client):
    response = client.post('/products', json=VALID)
    assert response.status_code == 201
    assert response.json()['id'] == 1
    assert response.json()['name'] == 'Keyboard'

def test_get_existing_product(client):
    product_id = client.post('/products', json=VALID).json()['id']
    response = client.get(f'/products/{product_id}')
    assert response.status_code == 200
    assert response.json()['price'] == 499.0

def test_update_product(client):
    product_id = client.post('/products', json=VALID).json()['id']
    updated = {'name': 'Mouse', 'price': 250.0, 'quantity': 2}
    response = client.put(f'/products/{product_id}', json=updated)
    assert response.status_code == 200
    assert response.json()['name'] == 'Mouse'

def test_delete_product(client):
    product_id = client.post('/products', json=VALID).json()['id']
    assert client.delete(f'/products/{product_id}').status_code == 204
    assert client.get(f'/products/{product_id}').status_code == 404

def test_missing_product_returns_404(client):
    assert client.get('/products/999').status_code == 404

@pytest.mark.parametrize('payload', [
    {'name': '', 'price': 100, 'quantity': 1},
    {'name': 'Bad', 'price': -1, 'quantity': 1},
    {'name': 'Bad', 'price': 100, 'quantity': -1},
    {'name': 'Bad', 'quantity': 1},
])
def test_invalid_product_returns_422(client, payload):
    response = client.post('/products', json=payload)
    assert response.status_code == 422
