# 校園失物招領系統｜Week 11

本資料夾含 Week 10 必做的程式、Week 11 測試套件、0A／0B／0C 兩輪測試，以及 0D 整合測試。

## 在本機執行

解壓縮後，在含有 `pytest.ini` 的資料夾開啟終端機。

```bash
python -m pip install pytest
python -m pytest
python mutation_check.py
```

## 套用到小組的既有 repo

1. 組長先用老師提供的原始 Week 11 kit 建立 `w11-kit` PR，合併後再開始第一輪。
2. 每輪從最新的 `main` 開分支，只修改該組員負責的測試檔。第一輪只加「第一輪」段落，合併後第二輪再加「第二輪」段落。

| 分工 | 測試檔 | 第一輪 | 第二輪 |
| --- | --- | --- | --- |
| 0A | `tests/test_repository.py` | `t1-0A` | `t2-0A` |
| 0B | `tests/test_service.py` | `t1-0B` | `t2-0B` |
| 0C | `tests/test_ai_parser.py` | `t1-0C` | `t2-0C` |
| 0D（加分 A） | `tests/test_integration.py` | `t1-0D` | — |

3. 請組員 review 各 PR，合併時選 Create a merge commit。必做 PR 合併並確認 pytest 全過後，由組長建立並推送 `w11`。0D 可另開 PR，合併後依手冊建立 `w11-bonus`。
4. 用 `python check_w11.py` 檢查 GitHub 上的紀錄。

加分 B 需要老師另外提供的 `sdd-w11-vendor-v1.1.zip`。
