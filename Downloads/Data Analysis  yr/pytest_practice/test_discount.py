import pytest
from discount import cal_discount


@pytest.mark.parametrize("price,discount,expected",[
    (500,5,475),(1000,5,950),(1000,10,900)
])

def test_discount(price,discount,expected):
    assert cal_discount(price,discount)==expected;