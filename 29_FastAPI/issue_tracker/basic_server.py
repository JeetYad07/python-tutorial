from fastapi import FastAPI

app = FastAPI()

items = [
    {"id":1,"name":"Item One"},
    {"id":2,"name":"Item Two"},
    {"id":3,"name":"Item Three"},

]

# creation of routes
@app.get('/health')
def health_check():
    return {"status":"App is running!"}

@app.get('/items')
def get_items():
    return items

@app.get('/items/{item_id}')
async def get_item_by_id(item_id: int):
    for item in items:
        if item['id'] == item_id:
            return item
    return {"error": "Item not found"}

@app.post('/items')
def create_item(item: dict):
    items.append(item)
    return item