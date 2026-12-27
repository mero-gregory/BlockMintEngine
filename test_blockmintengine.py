# test_blockmintengine.py
"""
Tests for BlockMintEngine module.
"""

import unittest
from blockmintengine import BlockMintEngine

class TestBlockMintEngine(unittest.TestCase):
    """Test cases for BlockMintEngine class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockMintEngine()
        self.assertIsInstance(instance, BlockMintEngine)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockMintEngine()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
