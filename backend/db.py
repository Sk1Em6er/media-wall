import sqlite3
from pathlib import Path

#固定数据库文件位置
DB_PATH = Path(__file__).parent / "media.db"


def get_connection():
    #连接数据库,并把查询结果转成字典
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    #初始化数据库
    conn = get_connection()
    conn.execute(
        """
    CREATE TABLE IF NOT EXISTS media_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        category TEXT NOT NULL,
        status TEXT NOT NULL,
        rating INT DEFAULT 0,
        cover_url TEXT DEFAULT '',
        review TEXT DEFAULT '',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
    )

    """
    )
    conn.commit()
    conn.close()

def add_item(title: str, category: str, status: str, rating: int = 0,
             cover_url: str = "", review: str = ""):
    conn = get_connection()
    cursor = conn.execute(
        """
        INSERT INTO media_items (title, category, status, rating, cover_url, review)
        VALUES (?, ?, ?, ?, ?, ?)

        """,
        (title, category, status, rating, cover_url, review)
    )
    conn.commit()
    new_id = cursor.lastrowid #拿到数据库自动分配的id
    conn.close()
    return new_id

def get_all_items():
    #查出数据库1里的所有记录
    conn = get_connection()
    rows = conn.execute("SELECT * FROM media_items ORDER BY id DESC").fetchall()
    conn.close()

    #把每一行转成普通Python字典，方便之后给FastAPI返回JSON
    result = []
    for row in rows:
        result.append(dict(row))
    return result

def get_item_by_id(item_id: int):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM media_items WHERE id = ?",
        (item_id,)

    ).fetchone()
    conn.close()

    if row is None:
        return None
    return dict(row)

#只有直接运行db.py时才会运行下面这段测试代码
if __name__ == "__main__":
    init_db()
    print("数据库初始化成功!")

    id1 = add_item("恋爱通告","movie","done",5,"","王力宏情怀加分")
    id2 = add_item("博德之门3","game","done",10,"","神作，此生无憾")
    print(f"成功插入两条记录, id分别是{id1},{id2}")

    #打印 
    items = get_all_items()
    print("当前数据库里所有记录：")
    for item in items:
        print(item)