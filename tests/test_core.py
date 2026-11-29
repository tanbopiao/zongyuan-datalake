import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from zongyuan_datalake.core import query


def test_query_filters():
    lake = [{"tag": "a"}, {"tag": "b"}, {"tag": "a", "n": 2}]
    assert query(lake, tag="a")["total"] == 2
    assert query(lake, tag="z")["total"] == 0  # 查不到如实说空
