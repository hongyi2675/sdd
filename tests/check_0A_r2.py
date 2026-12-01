import service
from checklib import check, new_db
from config import CATEGORIES

db = new_db()
check("0A-r2 類別清單有眼鏡", "眼鏡" in CATEGORIES, True)
check("0A-r2 可以登記眼鏡", service.report_found(db, "眼鏡", "操場")["ok"], True)
check("0A-r2 「其他」仍然是最後一個類別", CATEGORIES[-1], "其他")
