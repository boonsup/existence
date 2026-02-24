"""
Binary Philosophy: Implementing the Dyad in Code

This module demonstrates how the philosophical concept of the Dyad
(first distinction) manifests in computer science as binary systems.
"""

class PhilosophicalBit:
    """
    A bit that understands its philosophical significance as a distinction.
    
    In the Dyad philosophy, a distinction creates a boundary between
    two states. In computation, this is the binary choice: 0 or 1.
    """
    
    def __init__(self, value=None):
        """
        Initialize a philosophical bit.
        
        Args:
            value: Initial value (0, 1, or None for undetermined)
        
        Philosophy:
            The act of initialization is the first distinction -
            moving from potential (None) to actual (0 or 1).
        """
        if value is None:
            self._state = None  # Undifferentiated potential
            self._differentiated = False
        else:
            self._state = self._make_distinction(value)
            self._differentiated = True
    
    def _make_distinction(self, value):
        """The fundamental act: creating a distinction (0 or 1)."""
        if value not in (0, 1):
            raise ValueError("Distinction must be binary: 0 or 1")
        return value
    
    def differentiate(self, value):
        """
        Perform the philosophical act of differentiation.
        
        Philosophy:
            This is symmetry breaking - choosing one state over another,
            creating a boundary where there was none.
        """
        self._state = self._make_distinction(value)
        self._differentiated = True
        return self
    
    def toggle(self):
        """
        Switch between distinguished states.
        
        Philosophy:
            Maintaining the distinction while changing sides of the boundary.
            The boundary remains, but which side we're on changes.
        """
        if not self._differentiated:
            raise ValueError("Cannot toggle undifferentiated bit")
        self._state = 1 - self._state  # Switch 0↔1
        return self
    
    def combine(self, other, operation='AND'):
        """
        Combine with another distinction.
        
        Philosophy:
            Multiple distinctions interacting create complexity from simplicity.
            This is how complex computation emerges from binary choices.
        """
        if not (self._differentiated and other._differentiated):
            raise ValueError("Both bits must be differentiated to combine")
        
        operations = {
            'AND': self._state and other._state,
            'OR': self._state or other._state,
            'XOR': self._state ^ other._state,
            'NAND': not (self._state and other._state),
            'NOR': not (self._state or other._state)
        }
        
        result = PhilosophicalBit(operations.get(operation, 0))
        result._operation = operation
        return result
    
    def create_boundary(self, threshold=0.5):
        """
        Create a decision boundary for continuous values.
        
        Philosophy:
            Many real-world distinctions are fuzzy; we impose binary boundaries
            to make computational decisions.
        """
        if self._state is None:
            # If undifferentiated, we can still discuss boundaries conceptually
            return "Boundary exists in potential space"
        
        # For demonstration: if state represents a probability or confidence
        return "Above boundary" if self._state >= threshold else "Below boundary"
    
    @property
    def state(self):
        """Current distinguished state (0 or 1)."""
        return self._state
    
    @property
    def is_differentiated(self):
        """Whether this bit has made the primordial distinction."""
        return self._differentiated
    
    def __str__(self):
        if not self._differentiated:
            return "PhilosophicalBit(Undifferentiated)"
        return f"PhilosophicalBit({self._state})"
    
    def __repr__(self):
        return self.__str__()


class BinaryUniverse:
    """
    A universe of binary distinctions demonstrating emergent complexity.
    
    Philosophy:
        Just as the Dyad gives rise to all complexity through combination,
        multiple binary distinctions give rise to complex computational states.
    """
    
    def __init__(self, size=8):
        """
        Initialize a universe of binary distinctions.
        
        Args:
            size: Number of bits in the universe
        
        Philosophy:
            Each bit represents a fundamental distinction.
            Together, they create a space of possible states.
        """
        self.size = size
        self.bits = [PhilosophicalBit() for _ in range(size)]
        self._differentiated_count = 0
    
    def differentiate_all(self, pattern=None):
        """
        Differentiate all bits according to a pattern.
        
        Args:
            pattern: List of 0/1 values, or None for random
        
        Philosophy:
            The act of assigning values to all bits creates
            a specific state in the universe of possibilities.
        """
        import random
        
        if pattern is None:
            pattern = [random.randint(0, 1) for _ in range(self.size)]
        
        for i, bit in enumerate(self.bits):
            if i < len(pattern):
                bit.differentiate(pattern[i])
                if bit.is_differentiated:
                    self._differentiated_count += 1
        
        return self
    
    def count_states(self):
        """
        Count possible states in this binary universe.
        
        Philosophy:
            Each additional bit doubles the possibilities.
            This exponential growth demonstrates how complexity
            emerges from simple binary distinctions.
        """
        return 2 ** self.size
    
    def get_state(self):
        """Get current state as binary string."""
        return ''.join(str(bit.state) if bit.is_differentiated else 'X' 
                      for bit in self.bits)
    
    def entropy(self):
        """
        Calculate information entropy of the universe.
        
        Philosophy:
            Entropy measures the amount of distinction or information
            in the system. Maximum entropy = maximum differentiation.
        """
        if self._differentiated_count == 0:
            return 0  # No distinctions made
        
        # Simple entropy calculation
        differentiated_ratio = self._differentiated_count / self.size
        return -differentiated_ratio * (differentiated_ratio and 1)  # Avoid log(0)
    
    def apply_rule(self, rule_number):
        """
        Apply a cellular automaton rule to the universe.
        
        Philosophy:
            Simple rules applied to binary distinctions create
            complex, emergent behavior - a metaphor for how
            computation creates complexity from simplicity.
        """
        # Convert rule number to binary rule
        rule_bits = format(rule_number, '08b')
        rule_dict = {
            format(i, '03b'): int(rule_bits[7 - i])
            for i in range(8)
        }
        
        # Apply rule to create new state
        new_bits = []
        for i in range(self.size):
            # Get neighborhood (wrap around)
            left = self.bits[(i-1) % self.size].state
            center = self.bits[i].state
            right = self.bits[(i+1) % self.size].state
            
            if None in (left, center, right):
                new_bits.append(PhilosophicalBit())
            else:
                neighborhood = f"{left}{center}{right}"
                new_value = rule_dict.get(neighborhood, 0)
                new_bits.append(PhilosophicalBit(new_value))
        
        self.bits = new_bits
        return self
    
    def __str__(self):
        return f"BinaryUniverse(size={self.size}, state={self.get_state()})"


def demonstrate_philosophical_concepts():
    """Demonstrate key philosophical concepts through code."""
    
    print("=== Philosophical Binary Concepts ===\n")
    
    # 1. The Primordial Distinction
    print("1. The Primordial Distinction:")
    bit = PhilosophicalBit()
    print(f"   Initial: {bit} (undifferentiated potential)")
    bit.differentiate(1)
    print(f"   After differentiation: {bit} (actualized distinction)")
    print()
    
    # 2. Boundary Creation
    print("2. Boundary Creation:")
    bit0 = PhilosophicalBit(0)
    bit1 = PhilosophicalBit(1)
    print(f"   Bit 0: {bit0}, Boundary assessment: {bit0.create_boundary()}")
    print(f"   Bit 1: {bit1}, Boundary assessment: {bit1.create_boundary()}")
    print()
    
    # 3. Combination Creates Complexity
    print("3. Combination Creates Complexity:")
    result_and = bit0.combine(bit1, 'AND')
    result_or = bit0.combine(bit1, 'OR')
    result_xor = bit0.combine(bit1, 'XOR')
    print(f"   0 AND 1 = {result_and}")
    print(f"   0 OR 1 = {result_or}")
    print(f"   0 XOR 1 = {result_xor}")
    print()
    
    # 4. Emergent Complexity
    print("4. Emergent Complexity from Simple Distinctions:")
    universe = BinaryUniverse(4)
    universe.differentiate_all([1, 0, 1, 0])
    print(f"   Universe: {universe}")
    print(f"   Possible states: {universe.count_states()}")
    print(f"   Entropy: {universe.entropy():.3f}")
    print()
    
    # 5. Rule-based Emergence
    print("5. Rule-Based Emergent Behavior:")
    rule_30_universe = BinaryUniverse(16)
    # Start with single differentiated bit in middle
    pattern = [0] * 8 + [1] + [0] * 7
    rule_30_universe.differentiate_all(pattern)
    
    print("   Rule 30 Cellular Automaton (10 steps):")
    for step in range(10):
        print(f"   Step {step:2}: {rule_30_universe.get_state()}")
        rule_30_universe.apply_rule(30)
    print()
    
    # Philosophical Reflection
    print("=== Philosophical Reflection ===")
    print("""
    Each binary distinction is a computational instantiation 
    of the philosophical Dyad - the act of creating difference.
    
    From these simple distinctions emerge:
    - Numbers (binary representation)
    - Logic (Boolean operations)  
    - Information (bits as units)
    - Complexity (emergent patterns)
    
    The bit is not just a technical artifact;
    it is the computational manifestation of the
    primordial act of distinction that underlies
    all differentiation in the universe.
    """)


if __name__ == "__main__":
    demonstrate_philosophical_concepts()