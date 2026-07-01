from fastapi import FastAPI

app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    valid_status = ["pending", "paid", "cancelled"]

    if status not in valid_status:
        return {
            "message": "Trạng thái đơn hàng không hợp lệ"
        }

    result = []

    for order in orders:
        if order["status"] == status:
            result.append(order)

    return result
   # LỖI:
    # API đã nhận được Path Parameter "status" từ URL,
    # nhưng lại không sử dụng giá trị này để lọc dữ liệu.
    # Hàm chỉ trả về toàn bộ danh sách orders,
    # nên khi gọi /orders/status/pending vẫn nhận cả
    # pending, paid và cancelled.

    # CÁCH SỬA:
    # Kiểm tra status có hợp lệ hay không.
    # Nếu hợp lệ thì lọc danh sách orders theo status.
    # Nếu không hợp lệ thì trả về thông báo lỗi.

    return orders