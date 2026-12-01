"""0C 負責：AI 解讀層（ai_parser.py）的測試。

這一層不呼叫真的 AI：直接把「AI 可能的回覆」交給 parse_reply()，檢查整理出來的欄位。
上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
"""
import pytest

import ai_parser


# ---------------- 範例（老師提供）----------------
def test_parse_standard_reply():
    result = ai_parser.parse_reply("登記|雨傘|圖書館", "我在圖書館撿到一把傘")
    assert result["action"] == "登記"
    assert result["category"] == "雨傘"


@pytest.mark.parametrize("reply, user_text, field, expected", [
    ("", "隨便說說", "action", "未知"),          # AI 沒回覆
])
def test_parse_reply_fields(reply, user_text, field, expected):
    assert ai_parser.parse_reply(reply, user_text)[field] == expected


# ---------------- 第一輪：請從這裡開始加 ----------------


@pytest.mark.parametrize("reply, user_text, field, expected", [
    ("【登記】|【雨傘】|圖書館。", "我撿到雨傘", "action", "登記"),
    ("認領|未知|未知", "我要認領 3 號", "item_id", 3),
    ("查詢|耳機|教室", "找耳機", "category", "耳機"),
    ("查詢|耳機|月球", "找耳機", "location", "未知"),
])
def test_parse_reply_normalizes_fields(reply, user_text, field, expected):
    assert ai_parser.parse_reply(reply, user_text)[field] == expected


# ---------------- 第二輪：邊界與錯誤情況 ----------------
# 回覆出現兩個類別時，依文字中的出現順序選擇。
@pytest.mark.parametrize("combined, expected", [("雨傘水壺", "雨傘"), ("水壺雨傘", "水壺")])
def test_parse_reply_picks_first_category_in_reply(combined, expected):
    assert ai_parser.parse_reply(f"查詢|{combined}|教室", "找東西")["category"] == expected


# 編號來自使用者原話，支援多位數，目前不解析國字。
@pytest.mark.parametrize("user_text, expected", [("我要認領 12 號", 12), ("我要認領三號", None)])
def test_parse_reply_ignores_id_supplied_by_ai(user_text, expected):
    assert ai_parser.parse_reply("認領|未知|未知|99", user_text)["item_id"] == expected


# 缺少的欄位補未知，沒有編號就保留 None。
@pytest.mark.parametrize("reply, action, category", [
    ("查詢|耳機", "查詢", "耳機"),
    ("", "未知", "未知"),
    ("|耳機|", "未知", "耳機"),
])
def test_parse_reply_defaults_missing_fields(reply, action, category):
    assert ai_parser.parse_reply(reply, "請幫忙") == {
        "action": action, "category": category, "location": "未知", "item_id": None,
    }


@pytest.mark.parametrize("user_text, expected", [
    ("有人撿到學生證嗎", "查詢|學生證|未知"),
    ("我在操場撿到一個水壺", "登記|水壺|操場"),
])
def test_keyword_ask_distinguishes_search_from_report(user_text, expected):
    assert ai_parser.make_keyword_ask()(user_text) == expected
