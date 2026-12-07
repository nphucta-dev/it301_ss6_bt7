import pytest
from gio_mon import Basket


def test_pop_single_item():
    basket = Basket(["Chè"])
    assert basket.pop() == "Chè"
    assert basket.items() == []
    assert len(basket) == 0
    assert basket._data == [None]
    assert basket.moves == 0


def test_pop_empty():
    basket = Basket()
    with pytest.raises(IndexError, match="Chỉ số ngoài phạm vi phần tử"):
        basket.pop()
    assert len(basket) == 0
    assert basket._data == [None]
    assert basket.moves == 0


def test_remove_adjacent_duplicates():
    basket = Basket(["Trà đá", "Trà đá", "Bánh mì"])
    assert basket.remove("Trà đá") is None
    assert basket.items() == ["Trà đá", "Bánh mì"]
    assert len(basket) == 2
    assert basket._data == ["Trà đá", "Bánh mì", None]
    assert basket.checks == 1
    assert basket.moves == 2


def test_remove_missing():
    basket = Basket(["Phở bò", "Chè"])
    with pytest.raises(ValueError, match="không tìm thấy món"):
        basket.remove("Cơm tấm")
    assert basket.items() == ["Phở bò", "Chè"]
    assert len(basket) == 2
    assert basket.checks == 2
    assert basket.moves == 0
