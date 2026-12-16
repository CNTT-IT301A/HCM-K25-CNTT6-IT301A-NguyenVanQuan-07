"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục snapstudio: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_cap_doi_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DON01")
    q.enqueue("DON02")
    q.enqueue("DON03")

    ket_qua = q.roi_hang("DON03")

    assert ket_qua is True
    assert q.to_list() == ["DON01", "DON02"]
    assert q.size() == 2
    assert q.tail is not None
    assert q.tail.value == "DON02"


def test_roi_cap_doi_dau_hang():
    q = LinkedQueue()
    q.enqueue("DON01")
    q.enqueue("DON02")
    q.enqueue("DON03")

    ket_qua = q.roi_hang("DON01")

    assert ket_qua is True
    assert q.to_list() == ["DON02", "DON03"]
    assert q.size() == 2
    assert q.head is not None
    assert q.head.value == "DON02"


def test_roi_cap_doi_giua_hang_va_khong_co():
    q = LinkedQueue()
    q.enqueue("DON01")
    q.enqueue("DON02")
    q.enqueue("DON03")

    assert q.roi_hang("DON02") is True
    assert q.to_list() == ["DON01", "DON03"]
    assert q.size() == 2

    assert q.roi_hang("DON99") is False
    assert q.to_list() == ["DON01", "DON03"]
    assert q.size() == 2


def test_roi_hang_khi_rong_hoac_mot_phan_tu():
    q = LinkedQueue()
    assert q.roi_hang("DON01") is False
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None

    q.enqueue("DON01")
    assert q.roi_hang("DON01") is True
    assert q.to_list() == []
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None
