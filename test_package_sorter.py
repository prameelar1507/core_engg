import unittest
from package_sorter import sort


class TestPackageSorter(unittest.TestCase):
    
    def test_standard_package(self):
        """Small and light packages should be STANDARD"""
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")
        self.assertEqual(sort(50, 50, 50, 10), "STANDARD")
        self.assertEqual(sort(99, 99, 99, 19), "STANDARD")
    
    def test_bulky_by_volume(self):
        """Packages with volume >= 1,000,000 cm³ should be SPECIAL"""
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
        self.assertEqual(sort(200, 100, 50, 5), "SPECIAL")
    
    def test_heavy_package(self):
        """Packages with mass >= 20 kg should be SPECIAL"""
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")
        self.assertEqual(sort(50, 50, 50, 25), "SPECIAL")
    
    def test_rejected_bulky_and_heavy(self):
        """Packages that are both bulky and heavy should be REJECTED"""
        self.assertEqual(sort(150, 150, 150, 20), "REJECTED")
        self.assertEqual(sort(200, 100, 100, 25), "REJECTED")
        self.assertEqual(sort(150, 10, 10, 20), "REJECTED")
    
    def test_edge_cases(self):
        """Test boundary values"""
        # Just below thresholds - STANDARD
        self.assertEqual(sort(149, 149, 45, 19), "STANDARD")
        
        # Exactly at volume threshold - SPECIAL
        self.assertEqual(sort(100, 100, 100, 19), "SPECIAL")
        
        # Exactly at dimension threshold - SPECIAL
        self.assertEqual(sort(150, 10, 10, 19), "SPECIAL")
        
        # Both at thresholds - REJECTED
        self.assertEqual(sort(150, 150, 150, 20), "REJECTED")
    
    def test_minimal_values(self):
        """Test with minimal dimensions"""
        self.assertEqual(sort(1, 1, 1, 1), "STANDARD")
        self.assertEqual(sort(0, 0, 0, 0), "STANDARD")


if __name__ == "__main__":
    unittest.main()
