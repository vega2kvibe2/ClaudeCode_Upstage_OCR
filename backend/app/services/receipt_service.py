# 2주차 Day 3 구현 예정
# 영수증 CRUD 비즈니스 로직
#
# 구현 인터페이스:
#   def create_receipt(db, data: ReceiptCreate) -> Receipt
#   def get_receipts(db, page, limit, filters) -> tuple[list, int]
#   def get_receipt_by_id(db, receipt_id) -> Receipt | None
#   def update_receipt(db, receipt_id, data: ReceiptUpdate) -> Receipt
#   def delete_receipt(db, receipt_id) -> bool
