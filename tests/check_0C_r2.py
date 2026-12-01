import service
from checklib import check, new_db
from config import CATEGORIES

db = new_db()
check("0C-r2 類別清單有外套", "外套" in CATEGORIES, True)
check("0C-r2 可以登記外套", service.report_found(db, "外套", "操場")["ok"], True)
check("0C-r2 「其他」仍然是最後一個類別", CATEGORIES[-1], "其他")
