from fastapi import FastAPI, HTTPException

app = FastAPI()

# Giả lập database dạng dict để tra cứu nhanh
products = {
    1: {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    2: {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
}

@app.put("/products/{product_id}")
def update_product(product_id: int, update_data: dict):
    # 1. Kiểm tra tồn tại
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")

    # 2. Kiểm tra trùng mã (code)
    new_code = update_data.get("code")
    for pid, p in products.items():
        if p["code"] == new_code and pid != product_id:
            raise HTTPException(status_code=400, detail="Product code already exists")

    # 3. Cập nhật dữ liệu
    products[product_id].update(update_data)
    
    return products[product_id]