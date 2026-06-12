"""
四則演算 + 拡張数学計算 MCP サーバー
FastMCP を使用して HTTP/SSE トランスポートで提供します。
"""

import math
from typing import List
from fastmcp import FastMCP

mcp = FastMCP("arithmetic-mcp")


# ============================================================
# 基本四則演算
# ============================================================

@mcp.tool()
def add(a: float, b: float) -> float:
    """2つの数値を加算します (a + b)"""
    return a + b


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """2つの数値を減算します (a - b)"""
    return a - b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """2つの数値を乗算します (a × b)"""
    return a * b


@mcp.tool()
def divide(a: float, b: float) -> float:
    """2つの数値を除算します (a ÷ b)。ゼロ除算はエラーを返します。"""
    if b == 0:
        raise ValueError("ゼロ除算エラー: 除数にゼロは使用できません")
    return a / b


# ============================================================
# 累乗・根
# ============================================================

@mcp.tool()
def power(a: float, b: float) -> float:
    """a の b 乗を計算します (a ^ b)"""
    return math.pow(a, b)


@mcp.tool()
def sqrt(a: float) -> float:
    """a の平方根を計算します (√a)。負の数はエラーを返します。"""
    if a < 0:
        raise ValueError(f"負の数の平方根は計算できません: {a}")
    return math.sqrt(a)


# ============================================================
# 剰余
# ============================================================

@mcp.tool()
def modulo(a: float, b: float) -> float:
    """a を b で割った余りを計算します (a % b)"""
    if b == 0:
        raise ValueError("ゼロ除算エラー: 除数にゼロは使用できません")
    return a % b


# ============================================================
# 絶対値
# ============================================================

@mcp.tool()
def abs_value(a: float) -> float:
    """a の絶対値を計算します"""
    return abs(a)


# ============================================================
# 丸め処理
# ============================================================

@mcp.tool()
def round_value(a: float, digits: int = 0) -> float:
    """a を指定した桁数で四捨五入します。digits=0 で整数に丸めます。"""
    return round(a, digits)


@mcp.tool()
def floor_value(a: float) -> int:
    """a 以下の最大の整数（切り捨て）を返します"""
    return math.floor(a)


@mcp.tool()
def ceil_value(a: float) -> int:
    """a 以上の最小の整数（切り上げ）を返します"""
    return math.ceil(a)


# ============================================================
# パーセント計算
# ============================================================

@mcp.tool()
def percentage(a: float, percent: float) -> float:
    """a の percent% の値を計算します。例: percentage(200, 15) → 30.0"""
    return a * percent / 100


# ============================================================
# 対数
# ============================================================

@mcp.tool()
def log(a: float, base: float = math.e) -> float:
    """a の対数を計算します。base を指定しない場合は自然対数 (ln)。"""
    if a <= 0:
        raise ValueError(f"対数の真数は正の数である必要があります: {a}")
    if base <= 0 or base == 1:
        raise ValueError(f"対数の底は正の数かつ1以外である必要があります: {base}")
    return math.log(a, base)


# ============================================================
# リスト統計計算
# ============================================================

@mcp.tool()
def average(values: List[float]) -> float:
    """数値リストの平均値を計算します"""
    if not values:
        raise ValueError("リストが空です")
    return sum(values) / len(values)


@mcp.tool()
def sum_values(values: List[float]) -> float:
    """数値リストの合計を計算します"""
    if not values:
        raise ValueError("リストが空です")
    return sum(values)


@mcp.tool()
def max_value(values: List[float]) -> float:
    """数値リストの最大値を返します"""
    if not values:
        raise ValueError("リストが空です")
    return max(values)


@mcp.tool()
def min_value(values: List[float]) -> float:
    """数値リストの最小値を返します"""
    if not values:
        raise ValueError("リストが空です")
    return min(values)


# ============================================================
# バッチ計算（複数の計算を一度に実行）
# ============================================================

@mcp.tool()
def batch_calculate(operations: List[dict]) -> List[dict]:
    """
    複数の計算を一度に実行します。

    各操作は以下の形式で指定します:
    - 基本演算: {"operation": "add", "a": 10, "b": 5}
    - リスト演算: {"operation": "average", "values": [1, 2, 3]}
    - 単項演算: {"operation": "sqrt", "a": 16}
    - 丸め: {"operation": "round", "a": 3.14159, "digits": 2}
    - 対数: {"operation": "log", "a": 100, "base": 10}
    - パーセント: {"operation": "percentage", "a": 200, "percent": 15}

    利用可能な operation:
      add, subtract, multiply, divide, power, sqrt,
      modulo, abs, round, floor, ceil, percentage, log,
      average, sum, max, min

    結果は入力の各要素に "result" または "error" を追加したリストで返します。
    """
    results = []

    for i, op in enumerate(operations):
        operation = op.get("operation", "").lower()
        result_entry = dict(op)

        try:
            if operation == "add":
                result_entry["result"] = op["a"] + op["b"]
            elif operation == "subtract":
                result_entry["result"] = op["a"] - op["b"]
            elif operation == "multiply":
                result_entry["result"] = op["a"] * op["b"]
            elif operation == "divide":
                if op["b"] == 0:
                    raise ValueError("ゼロ除算エラー")
                result_entry["result"] = op["a"] / op["b"]
            elif operation == "power":
                result_entry["result"] = math.pow(op["a"], op["b"])
            elif operation == "sqrt":
                if op["a"] < 0:
                    raise ValueError(f"負の数の平方根は計算できません")
                result_entry["result"] = math.sqrt(op["a"])
            elif operation == "modulo":
                if op["b"] == 0:
                    raise ValueError("ゼロ除算エラー")
                result_entry["result"] = op["a"] % op["b"]
            elif operation == "abs":
                result_entry["result"] = abs(op["a"])
            elif operation == "round":
                digits = op.get("digits", 0)
                result_entry["result"] = round(op["a"], digits)
            elif operation == "floor":
                result_entry["result"] = math.floor(op["a"])
            elif operation == "ceil":
                result_entry["result"] = math.ceil(op["a"])
            elif operation == "percentage":
                result_entry["result"] = op["a"] * op["percent"] / 100
            elif operation == "log":
                base = op.get("base", math.e)
                if op["a"] <= 0:
                    raise ValueError("真数は正の数である必要があります")
                result_entry["result"] = math.log(op["a"], base)
            elif operation == "average":
                vals = op["values"]
                if not vals:
                    raise ValueError("リストが空です")
                result_entry["result"] = sum(vals) / len(vals)
            elif operation == "sum":
                vals = op["values"]
                if not vals:
                    raise ValueError("リストが空です")
                result_entry["result"] = sum(vals)
            elif operation == "max":
                vals = op["values"]
                if not vals:
                    raise ValueError("リストが空です")
                result_entry["result"] = max(vals)
            elif operation == "min":
                vals = op["values"]
                if not vals:
                    raise ValueError("リストが空です")
                result_entry["result"] = min(vals)
            else:
                raise ValueError(f"未知の操作です: '{operation}'")

        except Exception as e:
            result_entry["error"] = str(e)

        results.append(result_entry)

    return results


# ============================================================
# エントリポイント
# ============================================================

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8531))
    mcp.run(transport="streamable-http", host="0.0.0.0", port=port, path="/")
