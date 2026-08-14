import os
import tempfile
import unittest

import cv2
import numpy as np

from data.ava import _load_images


class TestLoadImages(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        for i in range(12):
            img = np.zeros((10, 10, 3), dtype=np.uint8)
            cv2.imwrite(os.path.join(self.tmpdir, f"{i:03d}.jpg"), img)

    def tearDown(self):
        for name in os.listdir(self.tmpdir):
            os.remove(os.path.join(self.tmpdir, name))
        os.rmdir(self.tmpdir)

    def test_invalid_direction_raises_before_path_check(self):
        """An invalid direction must be reported even if the folder is empty."""
        empty_dir = tempfile.mkdtemp()
        try:
            with self.assertRaises(ValueError) as cm:
                _load_images(empty_dir, num=4, direction="sideways")
            self.assertIn("Not recognized direction", str(cm.exception))
        finally:
            os.rmdir(empty_dir)

    def test_empty_folder_with_valid_direction_raises_path_error(self):
        empty_dir = tempfile.mkdtemp()
        try:
            with self.assertRaises(ValueError) as cm:
                _load_images(empty_dir, num=4, direction="forward")
            self.assertIn("not Found", str(cm.exception))
        finally:
            os.rmdir(empty_dir)

    def test_forward_direction(self):
        images = _load_images(
            self.tmpdir, num=4, fps=12, direction="forward"
        )
        self.assertEqual(len(images), 4)
        self.assertTrue(all(img is not None for img in images))

    def test_backward_direction(self):
        images = _load_images(
            self.tmpdir, num=4, fps=12, direction="backward"
        )
        self.assertEqual(len(images), 4)
        self.assertTrue(all(img is not None for img in images))


