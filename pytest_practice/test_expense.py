from expenses import calculate_total,calculate_average
import pytest

@pytest.fixture

def expenses():
     return [500,500,500]
 
def test_total(expenses):
    assert calculate_total(expenses) == 1500
    
def test_avg(expenses):
    assert calculate_average(expenses) == 500
    