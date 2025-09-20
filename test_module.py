# test_module.py
import unittest
import sea_level_predictor
import matplotlib as mpl

class SeaLevelTestCase(unittest.TestCase):
    def test_plot(self):
        ax = sea_level_predictor.draw_plot()
        self.assertIsInstance(ax, mpl.axes.Axes)

if __name__ == "__main__":
    unittest.main()
