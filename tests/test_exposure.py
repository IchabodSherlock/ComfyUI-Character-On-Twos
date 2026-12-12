import unittest

import torch

from exposure import CharacterExposure


class ExposureTests(unittest.TestCase):
    def setUp(self):
        self.fg = torch.arange(6, dtype=torch.float32).view(6,1,1,1).expand(6,1,2,3)/10
        self.bg = 1 - self.fg
        self.mask = torch.zeros(6,1,2)
        self.mask[::2,0,0] = 1

    def test_foreground_and_opacity_hold_but_plate_advances(self):
        out, = CharacterExposure().compose(self.fg, self.mask, self.bg, 1, 4)
        for t,k in enumerate([0,1,1,3,3,5]):
            alpha = self.mask[k].unsqueeze(-1)
            self.assertTrue(torch.equal(out[t], self.fg[k]*alpha + self.bg[t]*(1-alpha)))

    def test_static_plate_and_last_clamped_to_end(self):
        out, = CharacterExposure().compose(self.fg, self.mask, self.bg[:1], 0, 119)
        self.assertTrue(torch.equal(out[0], out[1]))
        self.assertTrue(torch.equal(out[4], out[5]))

    def test_refuses_misaligned_input(self):
        with self.assertRaises(ValueError):
            CharacterExposure().compose(self.fg, self.mask[0:1], self.bg, 0, 5)
