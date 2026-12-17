# test_ainftdiffusion.py
"""
Tests for AINFTDiffusion module.
"""

import unittest
from ainftdiffusion import AINFTDiffusion

class TestAINFTDiffusion(unittest.TestCase):
    """Test cases for AINFTDiffusion class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AINFTDiffusion()
        self.assertIsInstance(instance, AINFTDiffusion)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AINFTDiffusion()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
