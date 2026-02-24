"""
Tests for Chapter 1: The Dyad implementations.

These tests verify that our computational implementations correctly
reflect the philosophical concepts of the Dyad.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from chapter1.binary_philosophy import PhilosophicalBit, BinaryUniverse


def test_philosophical_bit_initialization():
    """Test that bits correctly represent philosophical states."""
    
    # Undifferentiated bit (potential)
    bit_undiff = PhilosophicalBit()
    assert bit_undiff.state is None
    assert not bit_undiff.is_differentiated
    assert str(bit_undiff) == "PhilosophicalBit(Undifferentiated)"
    
    # Differentiated bits (actualized)
    bit0 = PhilosophicalBit(0)
    assert bit0.state == 0
    assert bit0.is_differentiated
    assert str(bit0) == "PhilosophicalBit(0)"
    
    bit1 = PhilosophicalBit(1)
    assert bit1.state == 1
    assert bit1.is_differentiated
    assert str(bit1) == "PhilosophicalBit(1)"
    
    print("✓ Philosophical bit initialization tests passed")


def test_distinction_creation():
    """Test the fundamental act of creating distinctions."""
    
    bit = PhilosophicalBit()
    assert not bit.is_differentiated
    
    # Make the primordial distinction
    bit.differentiate(1)
    assert bit.is_differentiated
    assert bit.state == 1
    
    # Cannot differentiate with invalid values
    try:
        bit.differentiate(2)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass  # Expected
    
    print("✓ Distinction creation tests passed")


def test_boundary_operations():
    """Test operations that involve boundaries and distinctions."""
    
    bit0 = PhilosophicalBit(0)
    bit1 = PhilosophicalBit(1)
    
    # Toggle crosses the boundary
    assert bit0.state == 0
    bit0.toggle()
    assert bit0.state == 1
    bit0.toggle()
    assert bit0.state == 0
    
    # Boundary assessment
    assert "Below boundary" in bit0.create_boundary(0.5)
    assert "Above boundary" in bit1.create_boundary(0.5)
    
    print("✓ Boundary operation tests passed")


def test_combination_creates_complexity():
    """Test that combining distinctions creates new distinctions."""
    
    bit0 = PhilosophicalBit(0)
    bit1 = PhilosophicalBit(1)
    
    # AND combination
    result_and = bit0.combine(bit1, 'AND')
    assert result_and.state == 0
    
    # OR combination  
    result_or = bit0.combine(bit1, 'OR')
    assert result_or.state == 1
    
    # XOR combination
    result_xor = bit0.combine(bit1, 'XOR')
    assert result_xor.state == 1
    
    # NAND combination
    result_nand = bit0.combine(bit1, 'NAND')
    assert result_nand.state == 1
    
    print("✓ Combination tests passed")


def test_binary_universe():
    """Test the universe of binary distinctions."""
    
    universe = BinaryUniverse(4)
    assert universe.size == 4
    assert len(universe.bits) == 4
    
    # Initially undifferentiated
    assert universe.get_state() == "XXXX"
    assert universe.entropy() == 0
    
    # Differentiate
    universe.differentiate_all([1, 0, 1, 0])
    assert universe.get_state() == "1010"
    assert universe.entropy() > 0
    
    # Count possible states
    assert universe.count_states() == 16  # 2^4
    
    print("✓ Binary universe tests passed")


def test_emergent_behavior():
    """Test that simple rules create complex emergent behavior."""
    
    # Test Rule 30 (a simple rule that produces complex behavior)
    universe = BinaryUniverse(8)
    pattern = [0, 0, 0, 0, 1, 0, 0, 0]  # Single 1 in middle
    universe.differentiate_all(pattern)
    
    initial_state = universe.get_state()
    universe.apply_rule(30)
    new_state = universe.get_state()
    
    # Rule should change the state
    assert initial_state != new_state
    
    # After applying rule, should still have 8 bits
    assert len(universe.bits) == 8
    
    print("✓ Emergent behavior tests passed")


def test_philosophical_invariants():
    """Test philosophical invariants that should always hold."""
    
    # 1. Distinction is binary
    bit = PhilosophicalBit(0)
    assert bit.state in (0, 1, None)
    
    # 2. Toggle preserves distinction (doesn't make undifferentiated)
    bit.toggle()
    assert bit.is_differentiated
    
    # 3. Combination requires both bits to be differentiated
    bit1 = PhilosophicalBit()
    bit2 = PhilosophicalBit(1)
    try:
        bit1.combine(bit2)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass  # Expected
    
    # 4. Universe entropy is between 0 and 1 (normalized)
    universe = BinaryUniverse(4)
    universe.differentiate_all([1, 1, 1, 1])
    entropy = universe.entropy()
    assert 0 <= entropy <= 1
    
    print("✓ Philosophical invariant tests passed")


def run_all_tests():
    """Run all tests for Chapter 1."""
    
    print("\n" + "="*60)
    print("Testing Chapter 1: The Dyad (0-Everything)")
    print("="*60 + "\n")
    
    tests = [
        test_philosophical_bit_initialization,
        test_distinction_creation,
        test_boundary_operations,
        test_combination_creates_complexity,
        test_binary_universe,
        test_emergent_behavior,
        test_philosophical_invariants
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            failed += 1
            print(f"✗ {test.__name__} failed: {e}")
        except Exception as e:
            failed += 1
            print(f"✗ {test.__name__} raised exception: {e}")
    
    print("\n" + "="*60)
    print(f"Test Results: {passed} passed, {failed} failed")
    
    if failed == 0:
        print("✓ All Chapter 1 tests passed!")
        return True
    else:
        print("✗ Some tests failed")
        return False


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)