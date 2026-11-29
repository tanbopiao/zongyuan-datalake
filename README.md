# zongyuan-datalake 数据湖 · zongyuan-datalake

> 铭文：湖纳百川，一问即达

## 逻辑本体

湖查询体：湖内数据按标签归置，查询按标签过滤即达；查不到如实说空，不造数。

## 架构

```
src/zongyuan_datalake/core.py   # 核心算子
mcp_server.py # MCP stdio 服务入口
tests/test_core.py
```

## 算子注册

- `datalake.query.v1`

## 用法

```
python3 mcp_server.py（stdio）
```
