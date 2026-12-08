"""0A 負責：資料存取層（repository.py）的測試。

上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
提示：sample_db 裡有 1 號雨傘（圖書館）、2 號水壺（餐廳）、3 號雨傘（教室）。
"""
import pytest

import repository


# ---------------- 範例（老師提供）----------------
def test_add_item_returns_new_id(db):
    assert repository.add_item(db, "雨傘", "圖書館", "黑傘") == 1


def test_get_item_not_found_returns_none(db):
    assert repository.get_item(db, 99) is None


# ---------------- 第一輪：請從這裡開始加 ----------------


def test_get_item_returns_unclaimed_water_bottle(sample_db):
    item = repository.get_item(sample_db, 2)
    assert item["category"] == "水壺"
    assert item["location"] == "餐廳"
    assert item["status"] == "待認領"
    assert item["claimer"] is None


def test_find_items_filters_by_category(sample_db):
    items = repository.find_items(sample_db, category="雨傘")
    assert [item["id"] for item in items] == [1, 3]


def test_mark_claimed_updates_item(sample_db):
    assert repository.mark_claimed(sample_db, 1, "王小明") is True
    item = repository.get_item(sample_db, 1)
    assert item["status"] == "已認領"
    assert item["claimer"] == "王小明"


# ---------------- 第二輪：邊界與錯誤情況 ----------------
# 查詢只顯示仍可認領的物品。
def test_find_items_excludes_claimed_items(sample_db):
    assert repository.mark_claimed(sample_db, 1, "王小明") is True
    items = repository.find_items(sample_db, category="雨傘")
    assert [item["id"] for item in items] == [3]


# 重複認領不得覆寫原本的認領人。
def test_mark_claimed_refuses_second_claimer(sample_db):
    assert repository.mark_claimed(sample_db, 1, "王小明") is True
    assert repository.mark_claimed(sample_db, 1, "李小華") is False
    assert repository.get_item(sample_db, 1)["claimer"] == "王小明"


# 類別和地點要同時符合。
def test_find_items_combines_category_and_location(sample_db):
    items = repository.find_items(sample_db, category="雨傘", location="教室")
    assert [item["id"] for item in items] == [3]


# 每個人的認領件數獨立計算。
def test_count_claimed_by_counts_only_named_claimer(sample_db):
    assert repository.mark_claimed(sample_db, 1, "王小明") is True
    assert repository.mark_claimed(sample_db, 2, "王小明") is True
    assert repository.mark_claimed(sample_db, 3, "李小華") is True
    assert repository.count_claimed_by(sample_db, "王小明") == 2
    assert repository.count_claimed_by(sample_db, "路人") == 0


# 統計要保留沒有物品的類別，也要正確拆分各狀態。
def test_category_stats_includes_empty_categories_and_status_counts(sample_db):
    assert repository.mark_claimed(sample_db, 1, "王小明") is True
    rows = {row["類別"]: row for row in repository.category_stats(sample_db)}
    assert rows["鑰匙"] == {"類別": "鑰匙", "總件數": 0, "待認領": 0, "已認領": 0}
    assert rows["雨傘"] == {"類別": "雨傘", "總件數": 2, "待認領": 1, "已認領": 1}

def test_w12_category_stats_after_claim(sample_db):
repository.mark_claimed(sample_db, 1, "⼩明")
stats = {s["類別"]: s for s in repository.category_stats(sample_db)}
assert stats["⾬傘"]["總件數"] == 2
assert stats["⾬傘"]["已認領"] == 1
assert stats["⾬傘"]["待認領"] == 2