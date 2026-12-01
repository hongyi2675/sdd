"""0D（加分題 A）：整合測試。從「一句話」經過假 AI，一路測到資料庫。

上面是老師的範例；請加上你的測試。
"""
import service


# ---------------- 範例（老師提供）----------------
def test_register_by_sentence(db, fake_ai):
    ask = fake_ai({"我在餐廳撿到一張學生證": "登記|學生證|餐廳"})
    result = service.handle_message(db, "我在餐廳撿到一張學生證", "", ask)
    assert result["ok"] is True


# ---------------- 請從這裡開始加 ----------------


def test_register_then_search_by_sentence(db, fake_ai):
    report = "我在圖書館撿到耳機"
    search = "有圖書館的耳機嗎"
    ask = fake_ai({report: "登記|耳機|圖書館", search: "查詢|耳機|圖書館"})
    registered = service.handle_message(db, report, "", ask)
    assert registered["ok"] is True
    found = service.handle_message(db, search, "", ask)
    assert found["ok"] is True
    assert found["data"]["items"] == [
        {"id": registered["data"]["id"], "category": "耳機", "location": "圖書館"},
    ]


def test_claim_cannot_be_repeated_by_another_person(sample_db, fake_ai):
    text = "我要認領 2 號"
    ask = fake_ai({text: "認領|未知|未知"})
    assert service.handle_message(sample_db, text, "王小明", ask)["ok"] is True
    assert service.handle_message(sample_db, text, "李小華", ask)["ok"] is False


def test_unrelated_sentence_returns_failure(db, fake_ai):
    text = "幫我推薦晚餐"
    ask = fake_ai({text: "未知|未知|未知"})
    assert service.handle_message(db, text, "", ask)["ok"] is False


def test_missing_ai_reply_returns_failure(db, fake_ai):
    assert service.handle_message(db, "有遺失物嗎", "", fake_ai({}))["ok"] is False


def test_blank_message_returns_failure(db, fake_ai):
    result = service.handle_message(db, "  ", "", fake_ai({}))
    assert result["ok"] is False
    assert result["message"] == "請輸入內容。"
