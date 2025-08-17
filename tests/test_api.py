import pytest
from fastapi.testclient import TestClient


def test_read_root(client: TestClient):
    """ルートエンドポイントのテスト"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "version" in data
    assert "docs" in data


def test_health_check(client: TestClient):
    """ヘルスチェックエンドポイントのテスト"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "app" in data


def test_create_item_endpoint(client: TestClient):
    """アイテム作成エンドポイントのテスト"""
    response = client.post(
        "/items/",
        json={"title": "Test Item", "description": "Test Description"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Item"
    assert data["description"] == "Test Description"
    assert "id" in data


def test_read_item_endpoint(client: TestClient):
    """アイテム取得エンドポイントのテスト"""
    # アイテムを作成
    create_response = client.post(
        "/items/",
        json={"title": "Test Item", "description": "Test Description"}
    )
    created_item = create_response.json()
    item_id = created_item["id"]
    
    # アイテムを取得
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == item_id
    assert data["title"] == "Test Item"
    assert data["description"] == "Test Description"


def test_read_nonexistent_item_endpoint(client: TestClient):
    """存在しないアイテム取得エンドポイントのテスト"""
    response = client.get("/items/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"


def test_update_item_endpoint(client: TestClient):
    """アイテム更新エンドポイントのテスト"""
    # アイテムを作成
    create_response = client.post(
        "/items/",
        json={"title": "Original Title", "description": "Original Description"}
    )
    created_item = create_response.json()
    item_id = created_item["id"]
    
    # アイテムを更新
    response = client.put(
        f"/items/{item_id}",
        json={"title": "Updated Title", "description": "Updated Description"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == item_id
    assert data["title"] == "Updated Title"
    assert data["description"] == "Updated Description"


def test_update_nonexistent_item_endpoint(client: TestClient):
    """存在しないアイテム更新エンドポイントのテスト"""
    response = client.put(
        "/items/999",
        json={"title": "Test", "description": "Test"}
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"


def test_delete_item_endpoint(client: TestClient):
    """アイテム削除エンドポイントのテスト"""
    # アイテムを作成
    create_response = client.post(
        "/items/",
        json={"title": "To Delete", "description": "Delete me"}
    )
    created_item = create_response.json()
    item_id = created_item["id"]
    
    # アイテムを削除
    response = client.delete(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["ok"] is True
    
    # 削除されたことを確認
    get_response = client.get(f"/items/{item_id}")
    assert get_response.status_code == 404


def test_delete_nonexistent_item_endpoint(client: TestClient):
    """存在しないアイテム削除エンドポイントのテスト"""
    response = client.delete("/items/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"


def test_list_items_endpoint(client: TestClient):
    """アイテム一覧取得エンドポイントのテスト"""
    # 複数のアイテムを作成
    client.post("/items/", json={"title": "Item 1", "description": "Description 1"})
    client.post("/items/", json={"title": "Item 2", "description": "Description 2"})
    
    # アイテム一覧を取得
    response = client.get("/items/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Item 1"
    assert data[1]["title"] == "Item 2"


def test_list_items_with_pagination(client: TestClient):
    """ページネーション付きアイテム一覧取得のテスト"""
    # 複数のアイテムを作成
    for i in range(5):
        client.post("/items/", json={"title": f"Item {i}", "description": f"Description {i}"})
    
    # ページネーションでアイテム一覧を取得
    response = client.get("/items/?skip=2&limit=2")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Item 2"
    assert data[1]["title"] == "Item 3"
