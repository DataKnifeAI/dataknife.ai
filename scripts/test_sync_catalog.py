#!/usr/bin/env python3
"""Unit tests for catalog homepage filtering and skip list."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "sync_catalog", Path(__file__).with_name("sync_catalog.py")
)
assert _SPEC and _SPEC.loader
_MOD = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MOD)


class PublicHomepageTests(unittest.TestCase):
    def test_keeps_public_hosts(self) -> None:
        self.assertEqual(
            _MOD.public_homepage("https://hc.dataknife.ai/"),
            "https://hc.dataknife.ai/",
        )
        self.assertEqual(
            _MOD.public_homepage("https://ds.dataknife.ai/"),
            "https://ds.dataknife.ai/",
        )
        self.assertEqual(
            _MOD.public_homepage("https://dataknifeai.github.io/billet/"),
            "https://dataknifeai.github.io/billet/",
        )
        self.assertEqual(
            _MOD.public_homepage("https://www.timesplittersrewind.com/"),
            "https://www.timesplittersrewind.com/",
        )

    def test_drops_homelab_hosts(self) -> None:
        self.assertIsNone(_MOD.public_homepage("https://dockfire.dataknife.net/"))
        self.assertIsNone(_MOD.public_homepage("https://nojutsu.dataknife.net"))
        self.assertIsNone(_MOD.public_homepage("https://hermes.dataknife.net/"))
        self.assertIsNone(_MOD.public_homepage("https://sayagaki.dataknife.net/"))

    def test_empty(self) -> None:
        self.assertIsNone(_MOD.public_homepage(None))
        self.assertIsNone(_MOD.public_homepage(""))
        self.assertIsNone(_MOD.public_homepage("   "))


class SkipNamesTests(unittest.TestCase):
    def test_drops_github_workflows(self) -> None:
        self.assertIn("github-workflows", _MOD.SKIP_NAMES)


if __name__ == "__main__":
    unittest.main()
