import pytest
from app import crud, schemas, models


def test_create_item(db_session):
    """アイテム作成のテスト"""
    item_data = schemas.ItemCreate(title="Test Item", description="Test Description")
    item = crud.create_item(db=db_session, item=item_data)
    
    assert item.title == "Test Item"
    assert item.description == "Test Description"
    assert item.id is not None


def test_get_item(db_session):
    """アイテム取得のテスト"""
    # アイテムを作成
    item_data = schemas.ItemCreate(title="Test Item", description="Test Description")
    created_item = crud.create_item(db=db_session, item=item_data)
    
    # アイテムを取得
    retrieved_item = crud.get_item(db=db_session, item_id=created_item.id)
    
    assert retrieved_item is not None
    assert retrieved_item.id == created_item.id
    assert retrieved_item.title == "Test Item"
    assert retrieved_item.description == "Test Description"


def test_get_nonexistent_item(db_session):
    """存在しないアイテム取得のテスト"""
    item = crud.get_item(db=db_session, item_id=999)
    assert item is None


def test_get_items(db_session):
    """アイテム一覧取得のテスト"""
    # 複数のアイテムを作成
    item1_data = schemas.ItemCreate(title="Item 1", description="Description 1")
    item2_data = schemas.ItemCreate(title="Item 2", description="Description 2")
    
    crud.create_item(db=db_session, item=item1_data)
    crud.create_item(db=db_session, item=item2_data)
    
    # アイテム一覧を取得
    items = crud.get_items(db=db_session, skip=0, limit=10)
    
    assert len(items) == 2
    assert items[0].title == "Item 1"
    assert items[1].title == "Item 2"


def test_update_item(db_session):
    """アイテム更新のテスト"""
    # アイテムを作成
    item_data = schemas.ItemCreate(title="Original Title", description="Original Description")
    created_item = crud.create_item(db=db_session, item=item_data)
    
    # アイテムを更新
    updated_data = schemas.ItemCreate(title="Updated Title", description="Updated Description")
    updated_item = crud.update_item(db=db_session, item_id=created_item.id, item=updated_data)
    
    assert updated_item is not None
    assert updated_item.id == created_item.id
    assert updated_item.title == "Updated Title"
    assert updated_item.description == "Updated Description"


def test_update_nonexistent_item(db_session):
    """存在しないアイテム更新のテスト"""
    item_data = schemas.ItemCreate(title="Test", description="Test")
    updated_item = crud.update_item(db=db_session, item_id=999, item=item_data)
    assert updated_item is None


def test_delete_item(db_session):
    """アイテム削除のテスト"""
    # アイテムを作成
    item_data = schemas.ItemCreate(title="To Delete", description="Delete me")
    created_item = crud.create_item(db=db_session, item=item_data)
    
    # アイテムを削除
    result = crud.delete_item(db=db_session, item_id=created_item.id)
    assert result is True
    
    # 削除されたことを確認
    deleted_item = crud.get_item(db=db_session, item_id=created_item.id)
    assert deleted_item is None


def test_delete_nonexistent_item(db_session):
    """存在しないアイテム削除のテスト"""
    result = crud.delete_item(db=db_session, item_id=999)
    assert result is False
