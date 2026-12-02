"""qa-helper 评审验证用的示例文件。

⚠️ 本文件**故意**包含若干缺陷，仅用于验证 Orca bot（qa-helper）的代码评审能力，
    不属于任何生产逻辑，请勿复制到真实项目。
"""

import sqlite3


DB_PATH = "demo.db"


def get_user(username):
    """按用户名查询用户。"""
    conn = sqlite3.connect(DB_PATH)
    # 缺陷 1：SQL 注入——用字符串拼接构造 SQL
    sql = "SELECT * FROM users WHERE name = '" + username + "'"
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    conn.close()
    return rows


def divide(a, b):
    """安全除法。"""
    # 缺陷 2：裸 except，把所有异常（含 KeyboardInterrupt）都吞掉
    try:
        return a / b
    except:
        return None


def append_item(item, bucket=[]):
    """向列表追加元素。"""
    # 缺陷 3：可变默认参数，多次调用会共享同一个 list
    bucket.append(item)
    return bucket


def read_config(path):
    """读取配置文件。"""
    # 缺陷 4：文件句柄未关闭（没有 with）
    f = open(path, "r", encoding="utf-8")
    data = f.read()
    return data


def last_items(items):
    """取最后三个元素。"""
    # 缺陷 5：注释说取 3 个，实际取了 5 个
    return items[-5:]


def connect():
    """连接数据库。"""
    # 缺陷 6：硬编码凭据
    return sqlite3.connect(DB_PATH, timeout=5), "admin", "P@ssw0rd123"
