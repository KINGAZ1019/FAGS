import importlib.util
import sys
import types
import unittest
from pathlib import Path

import numpy as np


def _load_utils_module():
    sys.modules.setdefault("mitsuba", types.ModuleType("mitsuba"))
    utils_path = Path(__file__).resolve().parents[1] / "utils.py"
    spec = importlib.util.spec_from_file_location("scene_builder_utils", utils_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


utils = _load_utils_module()


class DrJitLikeFloat:
    def __init__(self, value):
        self._value = value

    def numpy(self):
        return np.array([self._value], dtype=np.float32)

    def __float__(self):
        raise TypeError("float() argument must be a string or a real number, not 'Float'")


class UtilsCompatibilityTests(unittest.TestCase):
    def test_scalar_float_accepts_drjit_like_value(self):
        self.assertAlmostEqual(utils._scalar_float(DrJitLikeFloat(0.25)), 0.25)

    def test_bartlett_accepts_transposed_sionna_positions(self):
        channel = np.ones(4, dtype=np.complex64)
        positions_n_by_3 = np.array(
            [[0.0, 0.0, 0.0], [0.5, 0.0, 0.0], [0.0, 0.5, 0.0], [0.5, 0.5, 0.0]]
        )

        expected = utils.bartlett_pas_algorithm_numpy(
            channel, positions_n_by_3, wavelength=1.0, grid_h=4, grid_w=8
        )
        actual = utils.bartlett_pas_algorithm_numpy(
            channel, positions_n_by_3.T, wavelength=1.0, grid_h=4, grid_w=8
        )

        np.testing.assert_allclose(actual, expected)

    def test_bartlett_rejects_positions_without_coordinate_axis(self):
        with self.assertRaisesRegex(ValueError, r"\[N_ant, 3\] or \[3, N_ant\]"):
            utils.bartlett_pas_algorithm_numpy(
                np.ones(4, dtype=np.complex64),
                np.zeros((2, 4)),
                wavelength=1.0,
                grid_h=4,
                grid_w=8,
            )


if __name__ == "__main__":
    unittest.main()
