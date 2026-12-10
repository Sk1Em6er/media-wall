from fastapi import FastAPI
from typing import Optional

#创建FastAPI实例
app = FastAPI(title="Media Wall API")

#假数据
FAKE_ITEMS = [
    {
        "id": 1,
        "title": "奥本海默",
        "category": "movie",
        "status": "done",
        "rating": 5,
        "review": "配乐和剪辑太震撼了"
    },
    {
        "id": 2,
        "title": "塞尔达传说：旷野之息",
        "category": "game",
        "status": "done",
        "rating": 5,
        "review": "真正的开放世界天花板"
    },
    {
        "id": 3,
        "title": "三体",
        "category": "book",
        "status": "doing",
        "rating": 4,
        "review": "宏大的宇宙观"
    },
]

#接口1 :根目录欢迎语（测试服务是否存活）
@app.get("/")
def root():
    return {"message": "Media Wall 后端成功启动！"}

#接口2: 获取打卡列表
@app.get("/api/items")
def get_items(category: Optional[str] = None):
    if category:
        return [item for item in FAKE_ITEMS if item["category"] == category]
    return FAKE_ITEMS
#接口3: 按ID获取单条记录
@app.get("/api/items/{item_id}")
def get_item(item_id : int):
    for item in FAKE_ITEMS:
        if item["id"] == item_id:
            return item
    return {"error": "找不到这条记录"}

#接口4: 返回当前总共有几条记录
@app.get("/api/stats")
def get_stats():
    return {"total": len(FAKE_ITEMS)}