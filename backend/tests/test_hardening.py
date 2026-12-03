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


from axiom.security import decrypt_secret, encrypt_secret


class SecretKeyModeTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        os.environ["AXIOM_DATA_DIR"] = self._tmp.name

    def tearDown(self):
        os.environ.pop("AXIOM_DATA_DIR", None)
        self._tmp.cleanup()

    def test_existing_world_readable_key_is_tightened(self):
        key_path = Path(self._tmp.name) / "secret.key"
        token = encrypt_secret("sk-live-secret")
        self.assertEqual(decrypt_secret(token), "sk-live-secret")
        os.chmod(key_path, 0o644)
        self.assertEqual(decrypt_secret(token), "sk-live-secret")
        self.assertEqual(stat.S_IMODE(key_path.stat().st_mode), 0o600)


from axiom.security import mask_secret


class SecretMaskTests(unittest.TestCase):
    def test_mask_hides_prefix_and_most_of_the_suffix(self):
        secret = "sk-live-secret-value"
        hint = mask_secret(secret)
        self.assertNotIn("sk-", hint)
        self.assertNotIn("live", hint)
        self.assertNotIn(secret[-4:], hint)
        self.assertTrue(hint.endswith("ue"))
        self.assertEqual(mask_secret("abcd"), "••••••••")
        self.assertEqual(mask_secret(""), "")


from axiom.errors import AxiomError
from axiom.neturl import clean_http_url, clean_proxy_url


class UrlCleanTests(unittest.TestCase):
    def test_http_urls_need_a_host_and_no_credentials(self):
        self.assertEqual(clean_http_url("  https://api.openai.com/v1  "), "https://api.openai.com/v1")
        self.assertEqual(clean_http_url("http://127.0.0.1:8080/v1"), "http://127.0.0.1:8080/v1")
        self.assertEqual(clean_http_url(""), "")
        for bad in ("file:///etc/passwd", "https://", "javascript:alert(1)", "https://user:pass@api.openai.com/v1", "ftp://example.com"):
            with self.subTest(bad=bad):
                with self.assertRaises(AxiomError):
                    clean_http_url(bad)

    def test_proxy_urls_require_a_host(self):
        self.assertEqual(clean_proxy_url("socks5://127.0.0.1:1080"), "socks5://127.0.0.1:1080")
        with self.assertRaises(AxiomError):
            clean_proxy_url("file://127.0.0.1")
        with self.assertRaises(AxiomError):
            clean_proxy_url("socks5://")


from axiom.config import configure_logging, data_dir


class DataDirModeTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        os.environ["AXIOM_DATA_DIR"] = self._tmp.name

    def tearDown(self):
        os.environ.pop("AXIOM_DATA_DIR", None)
        self._tmp.cleanup()

    def test_data_dir_and_log_are_restricted(self):
        path = data_dir()
        self.assertEqual(path, Path(self._tmp.name))
        self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o700)
        # Reset handlers so configure_logging actually opens the file.
        import logging
        logging.getLogger().handlers.clear()
        configure_logging()
        log = path / "axiom.log"
        self.assertTrue(log.is_file())
        self.assertEqual(stat.S_IMODE(log.stat().st_mode), 0o600)
