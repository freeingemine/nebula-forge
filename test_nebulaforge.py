# test_nebulaforge.py
"""
Tests for nebula-forge module.
"""

import unittest
from nebulaforge import nebula-forge

class Testnebula-forge(unittest.TestCase):
    """Test cases for nebula-forge class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = nebula-forge()
        self.assertIsInstance(instance, nebula-forge)
        
    def test_run_method(self):
        """Test the run method."""
        instance = nebula-forge()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
