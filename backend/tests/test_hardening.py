#!/usr/bin/env python3
"""Runtime tests of production axiom modules (stdlib + already-installed cryptography)."""
from __future__ import annotations

import os
import stat
import tempfile
import time
import unittest
from pathlib import Path

from axiom.security import hash_password, verify_password


class PasswordTests(unittest.TestCase):
    def test_roundtrip_and_wrong_password(self):
        stored = hash_password("correct horse")
        self.assertTrue(verify_password("correct horse", stored))
        self.assertFalse(verify_password("wrong", stored))
        self.assertFalse(verify_password("correct horse", "not-a-hash"))
        self.assertFalse(verify_password("correct horse", "pbkdf2_sha256$abc$00$00"))

    def test_absurd_iteration_count_is_rejected_quickly(self):
        stored = hash_password("secret")
        algorithm, _rounds, salt, digest = stored.split("$", 3)
        hostile = f"{algorithm}$1000000000${salt}${digest}"
        t0 = time.monotonic()
        self.assertFalse(verify_password("secret", hostile))
        self.assertLess(time.monotonic() - t0, 0.5)


if __name__ == "__main__":
    unittest.main()
