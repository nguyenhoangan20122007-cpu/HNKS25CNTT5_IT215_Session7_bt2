# STT	Dữ liệu/Endpoint gửi lên	Kết quả hiện tại	Kết quả đúng mong muốn	Lỗi phát hiện
# 1	PUT /orders/999/status với status="SHIPPING"	HTTP 200 OK { "statusCode": 200, "message": "Cập nhật thành công", "data": null }	HTTP 404 Not Found { "detail": "Order not found" }	Dùng print() nên không chặn luồng lỗi, vẫn chạy xuống return thành công
# 2	PUT /orders/1/status với status="TRONG_SANG"	HTTP 200 OK { "error": "Trạng thái không hợp lệ" }	HTTP 400 Bad Request { "detail": "Trạng thái không hợp lệ" }	Dùng return để báo lỗi nên sai mã HTTP, phải dùng raise HTTPExceptio0n



from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

VALID_STATUS = ["PENDING", "SHIPPING", "DELIVERED"]
class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if data.status not in VALID_STATUS:
        raise HTTPException(status_code=400, detail="Trạng thái không hợp lệ")
    order["status"] = data.status
    return {
        "statusCode": 200,
        "message": "Cập nhật thành công",
        "data": order
    }