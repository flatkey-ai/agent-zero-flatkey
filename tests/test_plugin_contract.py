"""Offline checks for the Flatkey provider plugin. Needs PyYAML."""

import re
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parent.parent


def load(name):
    return yaml.safe_load((ROOT / name).read_text(encoding="utf-8"))


class PluginContract(unittest.TestCase):
    def test_manifest(self):
        manifest = load("plugin.yaml")
        self.assertEqual(manifest["name"], "flatkey_provider")
        self.assertRegex(manifest["name"], r"^[a-z0-9_]+$")
        for field in ("title", "description", "version"):
            self.assertTrue(manifest[field].strip())
        self.assertLessEqual(len(manifest["title"]), 50)
        self.assertLessEqual(len(manifest["description"]), 500)

    def test_provider_entry(self):
        self.assertEqual(
            load("conf/model_providers.yaml"),
            {
                "chat": {
                    "flatkey": {
                        "name": "Flatkey",
                        "litellm_provider": "openai",
                        "models_list": {"endpoint_url": "/models"},
                        "kwargs": {
                            "a0_api_mode": "chat",
                            "api_base": "https://router.flatkey.ai/v1",
                        },
                    }
                }
            },
        )

    def test_no_key_in_the_repository(self):
        for path in ROOT.rglob("*"):
            if path.suffix in {".md", ".yaml", ".py"}:
                text = path.read_text(encoding="utf-8")
                self.assertIsNone(re.search(r"sk-[A-Za-z0-9]{20,}", text), path)


if __name__ == "__main__":
    unittest.main()
