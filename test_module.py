import unittest
from demographic_data_analyzer import calculate_demographics

class TestDemographics(unittest.TestCase):
    def setUp(self):
        self.results = calculate_demographics()

    def test_average_age_men(self):
        self.assertAlmostEqual(self.results['average_age_men'], 39.4)

    def test_percentage_bachelors(self):
        self.assertAlmostEqual(self.results['percentage_bachelors'], 16.4)

if __name__ == "__main__":
    unittest.main()
