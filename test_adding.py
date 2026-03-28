import pytest
from src.app import adding


class TestAdding:
    """Unit tests for the adding() function"""
    
    def test_adding_positive_numbers(self):
        """Test adding positive integers"""
        assert adding([1, 2, 3, 4]) == 10
    
    def test_adding_single_number(self):
        """Test adding a single number"""
        assert adding([5]) == 5
    
    def test_adding_negative_numbers(self):
        """Test adding negative numbers"""
        assert adding([-1, -2, -3]) == -6
    
    def test_adding_mixed_numbers(self):
        """Test adding positive and negative numbers"""
        assert adding([5, -3, 2, -1]) == 3
    
    def test_adding_floats(self):
        """Test adding floating point numbers"""
        assert adding([1.5, 2.5, 3.0]) == 7.0
    
    def test_adding_empty_list(self):
        """Test adding an empty list returns 0"""
        assert adding([]) == 0
    
    def test_adding_zero(self):
        """Test adding zero"""
        assert adding([0, 0, 0]) == 0
    
    def test_adding_large_numbers(self):
        """Test adding large numbers"""
        assert adding([1000000, 2000000, 3000000]) == 6000000
    
    def test_adding_tuple(self):
        """Test adding with tuple input"""
        assert adding((1, 2, 3)) == 6
    
    def test_adding_decimal_precision(self):
        """Test decimal precision"""
        result = adding([0.1, 0.2, 0.3])
        assert abs(result - 0.6) < 1e-9
