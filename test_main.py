import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

@pytest.fixture(scope='module', autouse=True)
def setup_and_teardown():
    # Здесь можно сделать инициализацию тестовой базы (если нужно)
    yield
    # Очистка ресурсов после завершения тестов (если нужно)

def test_get_recipes_empty():
    response = client.get("/recipes")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_recipe():
    recipe_data = {
        "name": "Тестовый рецепт",
        "cook_time": 60,
        "description": "Описание тестового рецепта",
        "ingredients": [{"name": "Вода"}, {"name": "Соль"}]
    }
    response = client.post("/recipes", json=recipe_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Тестовый рецепт"
    assert len(data["ingredients"]) == 2

def test_get_recipe_detail():
    # Предполагается, что id=1 существует после создания рецепта
    response = client.get("/recipes/1")
    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert "ingredients" in data
