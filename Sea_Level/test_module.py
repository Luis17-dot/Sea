import unittest
import sea_level_predictor
import matplotlib as mpl
import numpy as np


class LinePlotTestCase(unittest.TestCase):
    def setUp(self):
        self.ax = sea_level_predictor.draw_plot()

    def test_plot_title(self):
        actual = self.ax.get_title()
        expected = "Rise in Sea Level"
        self.assertEqual(actual, expected,
                         "Expected line plot title to be 'Rise in Sea Level'")

    def test_plot_labels(self):
        actual = self.ax.get_xlabel()
        expected = "Year"
        self.assertEqual(actual, expected,
                         "Expected line plot xlabel to be 'Year'")
        actual = self.ax.get_ylabel()
        expected = "Sea Level (inches)"
        self.assertEqual(
            actual, expected, "Expected line plot ylabel to be 'Sea Level (inches)'")

    def test_plot_data_points(self):
        actual = self.ax.get_children()[0].get_offsets().data.tolist()
        self.assertGreater(
            len(actual), 0, "Expected number of data points to be greater than 0")

    def test_plot_lines(self):
        actual = self.ax.get_lines()
        self.assertEqual(len(actual), 2, "Expected two lines in line plot")


if __name__ == "__main__":
    unittest.main(argv=['first-arg-is-ignored'], exit=False)
