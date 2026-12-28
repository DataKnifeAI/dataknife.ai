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


class CatalogMapsTests(unittest.TestCase):
    def test_gitlab_mirror_uses_github_slug(self) -> None:
        by_name = {
            "bolster": {"web_url": "https://gitlab.com/dk-raas/dkai/agents/bolster"},
        }
        self.assertEqual(
            _MOD.gitlab_mirror("bolster", by_name)["web_url"],
            "https://gitlab.com/dk-raas/dkai/agents/bolster",
        )
        self.assertIsNone(_MOD.gitlab_mirror("inferge", by_name))
        self.assertIsNone(_MOD.gitlab_mirror("billet", by_name))
        self.assertIsNone(_MOD.gitlab_mirror("hamon", by_name))
        self.assertFalse(hasattr(_MOD, "GITLAB_MIRROR_ALIAS"))
        self.assertNotIn("slashbay", by_name)
        self.assertNotIn("coldberth", by_name)
        self.assertNotIn("helmrail", by_name)
        self.assertNotIn("fleetshade", by_name)

    def test_stale_alias_slugs_are_not_used(self) -> None:
        """Those GitLab paths 404; looking them up must not attach a URL."""
        by_name = {
            "slashbay": {"web_url": "https://gitlab.com/dk-raas/dkai/agents/slashbay"},
            "coldberth": {"web_url": "https://gitlab.com/dk-raas/dkai/tools/coldberth"},
            "helmrail": {"web_url": "https://gitlab.com/dk-raas/dkai/agents/helmrail"},
            "fleetshade": {"web_url": "https://gitlab.com/dk-raas/dkai/agents/fleetshade"},
        }
        self.assertIsNone(_MOD.gitlab_mirror("inferge", by_name))
        self.assertIsNone(_MOD.gitlab_mirror("billet", by_name))
        self.assertIsNone(_MOD.gitlab_mirror("bolster", by_name))
        self.assertIsNone(_MOD.gitlab_mirror("hamon", by_name))

    def test_categories_for_new_public_products(self) -> None:
        self.assertEqual(_MOD.category_for("hadori"), "Platform")
        self.assertEqual(_MOD.category_for("fumibashi"), "Platform")
        self.assertEqual(_MOD.category_for("hamon"), "Agents")
        self.assertEqual(_MOD.category_for("tang"), "Agents")
        self.assertEqual(_MOD.category_for("ripknife"), "Platform")
        self.assertEqual(_MOD.category_for("gitops-fleet"), "Platform")
        self.assertEqual(_MOD.category_for("nojutsu-mcp"), "MCP")
        self.assertEqual(_MOD.STATUS["hadori"], "Active")
        self.assertEqual(_MOD.STATUS["fumibashi"], "Active")
        self.assertEqual(_MOD.STATUS["hamon"], "Active")
        self.assertEqual(_MOD.STATUS["tang"], "Active")
        self.assertEqual(_MOD.STATUS["nojutsu-mcp"], "Active")


if __name__ == "__main__":
    unittest.main()
