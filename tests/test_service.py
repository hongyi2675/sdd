"""0B 負責：商業規則層（service.py）的測試。

上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
提示：service 的每個函式都回傳 {"ok": ..., "message": ..., "data": ...}，大多只要檢查 ["ok"]。
"""
import pytest

import service


# ---------------- 範例（老師提供）----------------
def test_report_found_normal(db):
    assert service.report_found(db, "雨傘", "圖書館")["ok"] is True


@pytest.mark.parametrize("item_id, claimer, expected_ok", [
    (1, "王小明", True),      # 正常：認領 1 號
    (99, "王小明", False),    # 錯誤：沒有 99 號
])
def test_claim(sample_db, item_id, claimer, expected_ok):
    assert service.claim(sample_db, item_id, claimer)["ok"] is expected_ok


# ---------------- 第一輪：請從這裡開始加 ----------------


@pytest.mark.parametrize("category, location, expected_ok", [
    ("水壺", "圖書館", True),
    ("飛機", "圖書館", False),
    ("水壺", None, False),
    ("水壺", "月球", False),
])
def test_report_found_validates_category_and_location(db, category, location, expected_ok):
    assert service.report_found(db, category, location)["ok"] is expected_ok


def test_claim_requires_item_id(sample_db):
    assert service.claim(sample_db, None, "王小明")["ok"] is False


def test_search_finds_both_umbrellas(sample_db):
    result = service.search(sample_db, "雨傘", None)
    assert result["ok"] is True
    assert len(result["data"]["items"]) == 2


# ---------------- 第二輪：邊界與錯誤情況 ----------------
# 描述上限包含第 50 字。
@pytest.mark.parametrize("length, expected_ok", [(50, True), (51, False), (100, False)])
def test_report_found_description_length_limit(db, length, expected_ok):
    result = service.report_found(db, "水壺", "教室", "藍" * length)
    assert result["ok"] is expected_ok


# 一人認領兩件後，第三件仍應可由別人認領。
def test_claim_refuses_third_item_for_same_person(sample_db):
    assert service.claim(sample_db, 1, "王小明")["ok"] is True
    assert service.claim(sample_db, 2, " 王小明 ")["ok"] is True
    assert service.claim(sample_db, 3, "王小明")["ok"] is False
    assert service.claim(sample_db, 3, "李小華")["ok"] is True


# 空白姓名一律拒絕。
@pytest.mark.parametrize("claimer", ["", "  ", None])
def test_claim_refuses_missing_name(sample_db, claimer):
    assert service.claim(sample_db, 1, claimer)["ok"] is False


def test_search_requires_at_least_one_filter(sample_db):
    assert service.search(sample_db)["ok"] is False


def test_handle_message_can_search_by_location_only(sample_db, fake_ai):
    text = "有人在餐廳撿到東西嗎"
    result = service.handle_message(sample_db, text, "", fake_ai({text: "查詢|未知|餐廳"}))
    assert result["ok"] is True
    assert [item["id"] for item in result["data"]["items"]] == [2]


def test_search_returns_empty_list_when_no_match(sample_db):
    result = service.search(sample_db, "學生證")
    assert result["ok"] is True
    assert result["data"]["items"] == []
