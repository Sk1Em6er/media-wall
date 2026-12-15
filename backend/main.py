from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from backend.db import (
    init_db, 
    add_item, 
    get_all_items, 
    get_item_by_id,
    update_item,
    delete_item,)


#创建FastAPI实例
app = FastAPI(title="Media Wall API")

init_db()
class ItemCreate(BaseModel):
    title: str = Field(..., min_length = 1)
    category: str = Field(..., min_length=1)
    status: str = Field(default="todo")
    rating: int = Field(default=0, ge=0, le=5)
    cover_url: str = Field(default="")
    review: str = Field(default="")

#接口1 :根目录欢迎语（测试服务是否存活）
@app.get("/")
def root():
    return {"message": "Media Wall 后端成功启动！已接入SQLite"}

#接口2: 获取打卡列表
@app.get("/api/items")
def list_items(
    category: Optional[str] = None,
    status: Optional[str] = None,
    keyword: Optional[str] = None,
):
    return get_all_items(category=category, status=status, keyword=keyword)
    
#接口3: 按ID获取单条记录
@app.get("/api/items/{item_id}")
def read_item(item_id : int):
    item = get_item_by_id(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="我找不到这条记录")
    return item

#接口4：新增一条打卡记录
@app.post("/api/items",status_code = 201)
def create_item(item: ItemCreate):
    new_id = add_item(
        title=item.title,
        category=item.category,
        status=item.status,
        rating=item.rating,
        cover_url=item.cover_url,
        review=item.review,

    )
    return get_item_by_id(new_id)



#接口5: 返回当前总共有几条记录
@app.get("/api/stats")
def get_stats():
    items = get_all_items()
    return {"total": len(items)}

#接口6：通过id修改记录
@app.put("/api/items/{item_id}")
def edit_item(item_id: int, item: ItemCreate):
    success = update_item(
        item_id=item_id,
        title=item.title,
        category=item.category,
        status=item.status,
        rating=item.rating,
        cover_url=item.cover_url,
        review=item.review,
    )
    if not success:
        raise HTTPException(status_code=404, detail="找不到要修改的记录")
    return get_item_by_id(item_id)

#接口7:删除指定ID的记录
@app.delete("/api/items/{item_id}")
def remove_item(item_id: int):
    success = delete_item(item_id)
    if not success:
        raise HTTPException(status_code=404, detail="找不到要删除的记录")
    return {"message": "删除成功", "id": item_id}