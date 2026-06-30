import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_all_posts_returns_200():
    """Проверяем, что сервер отдает список всех постов и он не пустой."""
    response = requests.get(f"{BASE_URL}/posts")
    
    # Проверяем код ответа
    assert response.status_code == 200
    
    # Проверяем тип данных: сервер должен вернуть именно список (list)
    assert isinstance(response.json(), list), "Ожидался список постов"
    
    # Проверяем, что в списке есть элементы
    assert len(response.json()) > 0, "Список постов оказался пустым"

def test_get_single_post_by_id():
    """Проверяем получение одного конкретного поста по его ID."""
    post_id = 1
    response = requests.get(f"{BASE_URL}/posts/{post_id}")
    
    assert response.status_code == 200
    
    # Проверяем, что вернулся именно тот ID, который мы запрашивали
    data = response.json()
    assert data["id"] == post_id
    # Проверяем, что у поста есть заголовки и текст
    assert "title" in data
    assert "body" in data

def test_create_new_post():
    """Проверяем создание нового поста через метод POST."""
    payload = {
        "title": "QA Automation Lesson",
        "body": "This is a simple automated test for my portfolio",
        "userId": 7
    }
    
    response = requests.post(f"{BASE_URL}/posts", json=payload)
    
    # 201 означает, что ресурс на сервере успешно создан
    assert response.status_code == 201
    
    # Проверяем, что сервер сохранил именно наш заголовок
    assert response.json()["title"] == payload["title"]