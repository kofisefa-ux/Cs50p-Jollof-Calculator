from pricing import calculate_delivery_fee, apply_promo
import pytest

def test_calculate_delivery_fee():
    subtotal = 20.0
    distance_km = 4.0
    assert calculate_delivery_fee(subtotal, distance_km) == 7.50

    assert calculate_delivery_fee(50.0, 10.0) == 0.0
    assert calculate_delivery_fee(20.0, 0.0) == 2.50

    with pytest.raises(ValueError):
        calculate_delivery_fee(-1.0, 2.0)




def test_apply_promo():
    total = 40.0
    code = " save10 "
    assert apply_promo(total, code) == 36.0

    assert apply_promo(3.0, "FLAT5") == 0.0
    with pytest.raises(ValueError):
        apply_promo(20.0, "BADCODE")

    