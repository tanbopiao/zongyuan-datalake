"""数据湖：查询算子。"""
from __future__ import annotations
from typing import Any, Dict, List


def query(lake: List[Dict[str, Any]], **filters: Any) -> Dict[str, Any]:
    """按字段过滤湖内记录；命中与总数一并返回。"""
    hits = [r for r in lake if all(r.get(k) == v for k, v in filters.items())]
    return {"hits": hits, "total": len(hits)}


DISPATCH = {"query": query}
TOOLS_META = {"query": {"desc": "按标签查询数据湖", "schema": {"type": "object", "properties": {}}}}
