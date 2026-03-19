"""
Test file for main.py - Testing the calculate_pi function
"""
import math
from main import calculate_pi


def test_calculate_pi_accuracy():
    """Test that calculate_pi returns pi accurate to 5 decimal places"""
    calculated_pi = calculate_pi()
    expected_pi = 3.14159  # Pi to 5 decimal places
    
    print(f"Calculated Pi: {calculated_pi}")
    print(f"Expected Pi:   {expected_pi}")
    
    # Check if the result matches expected value
    assert calculated_pi == expected_pi, f"Expected {expected_pi}, but got {calculated_pi}"
    print("✓ Test passed: Pi calculated correctly to 5 decimal places")


def test_calculate_pi_vs_math_pi():
    """Test that calculate_pi is close to math.pi"""
    calculated_pi = calculate_pi()
    actual_pi = math.pi
    
    print(f"\nCalculated Pi: {calculated_pi}")
    print(f"Math.pi:       {actual_pi}")
    print(f"Difference:    {abs(calculated_pi - actual_pi)}")
    
    # Check if the difference is less than 0.000005 (within 5 decimal place tolerance)
    assert abs(calculated_pi - actual_pi) < 0.000005, \
        f"Calculated pi {calculated_pi} differs too much from actual pi {actual_pi}"
    print("✓ Test passed: Calculated pi is very close to math.pi")


def test_calculate_pi_type():
    """Test that calculate_pi returns a numeric type"""
    result = calculate_pi()
    
    print(f"\nResult type: {type(result)}")
    print(f"Result value: {result}")
    
    assert isinstance(result, (int, float)), f"Expected numeric type, got {type(result)}"
    print("✓ Test passed: Result is a numeric type")


def test_calculate_pi_range():
    """Test that calculate_pi returns a value in the expected range"""
    result = calculate_pi()
    
    print(f"\nCalculated Pi: {result}")
    print(f"Valid range: 3.14 to 3.15")
    
    assert 3.14 <= result <= 3.15, f"Pi value {result} is outside expected range"
    print("✓ Test passed: Pi is within expected range")


if __name__ == "__main__":
    print("=" * 60)
    print("Testing calculate_pi() function")
    print("=" * 60)
    
    try:
        test_calculate_pi_accuracy()
        test_calculate_pi_vs_math_pi()
        test_calculate_pi_type()
        test_calculate_pi_range()
        
        print("\n" + "=" * 60)
        print("ALL TESTS PASSED! ✓")
        print("=" * 60)
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
