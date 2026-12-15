import copy
import datetime as dt
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).parents[1]
SPEC = importlib.util.spec_from_file_location("check_catalog", ROOT / "scripts/check_catalog.py")
catalog = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(catalog)


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.audit = json.loads((ROOT / "data/catalog-audit.json").read_text(encoding="utf-8"))

    def check(self, text=None, audit=None):
        return catalog.check_catalog(
            self.text if text is None else text,
            self.audit if audit is None else audit,
        )

    def test_reviewed_inventory_passes(self):
        self.assertEqual(self.check(), [])

    def test_retired_mdk_connector_link_is_rejected(self):
        text = self.text + "\n[Goose](https://github.com/marmot-protocol/mdk/tree/master/integrations/goose/marmot)\n"
        self.assertIn("retired MDK connector link; use Marmot Agents installers", self.check(text=text))

    def test_previous_repositories_are_retained_or_explicitly_removed(self):
        urls = [r["repository"] for r in self.audit["repositories"]]
        self.assertEqual(len(set(urls)), len(urls))
        baseline = json.loads((ROOT / "tests/fixtures/catalog-repositories-20260909.json").read_text())
        current = {catalog.canonical_repository(url) for url in urls}
        removed = {catalog.canonical_repository(r["repository"]) for r in self.audit["removed_repositories"]}
        self.assertEqual(removed, {
            "https://codeberg.org/tuxor/nostrbotkit",
            "https://github.com/marmot-protocol/goggles",
        })
        self.assertTrue(set(baseline).issubset(current | removed))
        self.assertFalse(current & removed)

    def test_nostrbotkit_removed_without_inventing_abandonment(self):
        self.assertNotIn("NostrBotKit", self.text)
        removal = self.audit["removed_repositories"][0]
        self.assertIn("explicit request", removal["reason"])
        self.assertIn("HTTP 404", removal["reason"])
        self.assertNotIn("commit", removal)

    def test_invalid_removal_inventory_fails(self):
        for value in (None, [None], [{}]):
            with self.subTest(value=value):
                audit = copy.deepcopy(self.audit)
                audit["removed_repositories"] = value
                self.assertTrue(any("removal" in e for e in self.check(audit=audit)))

    def test_removal_requires_reason_date_and_absence_from_inventory(self):
        tomorrow = (dt.datetime.now(dt.timezone.utc).date() + dt.timedelta(days=1)).isoformat()
        for field, value in (("reason", ""), ("removed_on", tomorrow),
                             ("repository", self.audit["repositories"][0]["repository"])):
            with self.subTest(field=field):
                audit = copy.deepcopy(self.audit)
                audit["removed_repositories"][0][field] = value
                self.assertTrue(any("removal" in e for e in self.check(audit=audit)))

    def test_activity_is_an_exact_label_not_a_substring(self):
        text = self.text.replace("**v1, inactive, alpha**", "**v1, inactiveish, alpha**", 1)
        self.assertTrue(any("exact" in error for error in self.check(text=text)))

    def test_labels_and_last_dates_must_match_snapshot(self):
        for old, new in (
            ("**v1, inactive, alpha**", "**v2, active, alpha**"),
            ("**2026-04-01**", "**2026-09-30**"),
        ):
            with self.subTest(new=new):
                self.assertTrue(self.check(text=self.text.replace(old, new, 1)))

    def test_generation_is_not_inferred_from_name(self):
        record = next(r for r in self.audit["repositories"] if "Tubestr" in r["repository"])
        self.assertEqual(record["generation"], "v1")
        self.assertTrue(any("native/mdk_bridge/Cargo.toml" in url for url in record["generation_evidence"]))

    def test_source_verified_generations_replace_catch_all(self):
        expected = {
            "Haven-App": "v2", "marmots-web-chat": "v2", "whistle": "v2",
            "tubestr-v2": "v1", "marmot-server": "v1", "openclaw-marmot": "v1",
            "quartz": "adjacent",
        }
        for name, generation in expected.items():
            with self.subTest(name=name):
                record = next(r for r in self.audit["repositories"] if r["repository"].endswith("/" + name))
                self.assertEqual(record["generation"], generation)
                self.assertTrue(record["generation_evidence"])
                self.assertTrue(any(record["commit"] in url for url in record["generation_evidence"]))
        self.assertNotIn("Migrating or version not yet verified", self.text)
        self.assertNotIn("transitional", catalog.GENERATIONS)

    def test_unknown_active_implementation_is_rejected(self):
        record = next(r for r in self.audit["repositories"] if r["repository"].endswith("/whistle"))
        record["generation"] = "unknown"
        self.assertTrue(any("verified protocol generation" in e for e in self.check()))

    def test_private_source_is_not_fabricated_as_verified(self):
        record = next(r for r in self.audit["repositories"] if r["repository"].endswith("/mafrend-zapstore"))
        self.assertEqual(record["source_kind"], "store-metadata")
        self.assertEqual(record["generation"], "unknown")

    def test_removed_catch_all_cannot_return(self):
        text = self.text.replace("## Closed-source apps", "## Migrating or version not yet verified")
        self.assertTrue(any("obsolete catalog" in e for e in self.check(text=text)))

    def test_classification_evidence_requires_immutable_source(self):
        record = next(r for r in self.audit["repositories"] if r["repository"].endswith("/Haven-App"))
        record["generation_evidence"][0] = record["repository"] + "/blob/main/haven-core/Cargo.toml"
        self.assertTrue(any("immutable" in e for e in self.check()))

    def test_registry_classification_requires_integrity(self):
        record = next(r for r in self.audit["repositories"] if r["repository"].endswith("/marmot-server"))
        del record["dependency_integrity"]
        self.assertTrue(any("package integrity" in e for e in self.check()))

    def test_deleted_entry_and_missing_audit_record_fail(self):
        lines = self.text.splitlines()
        removed = "\n".join(l for l in lines if not l.startswith("- [Pika]"))
        self.assertTrue(any("missing from catalog" in e for e in self.check(text=removed)))
        self.audit["repositories"].pop(0)
        self.assertTrue(any("missing from audit" in e for e in self.check()))

    def test_legend_belongs_below_catalog(self):
        text = "## What the labels mean\n\n" + self.text
        self.assertTrue(any("legend" in e for e in self.check(text=text)))

    def test_archived_overrides_recent_commit(self):
        record = next(r for r in self.audit["repositories"] if r["repository"].endswith("/whitenoise"))
        self.assertEqual(record["activity"], "archived")
        record["activity"] = "active"
        self.assertTrue(any("activity should be archived" in e for e in self.check()))

    def test_maintainer_deprecation_requires_pinned_evidence(self):
        record = next(r for r in self.audit["repositories"] if r["repository"].endswith("/wn-tui"))
        # Keep this deprecation test independent of the repository's real age.
        record["last_commit_at"] = record.get("checked_at", self.audit["checked_at"])
        del record["deprecation_evidence"]
        self.assertTrue(any("activity should be active" in e for e in self.check()))

    def test_bad_or_future_commit_dates_fail(self):
        record = self.audit["repositories"][0]
        checked = dt.datetime.fromisoformat(
            record.get("checked_at", self.audit["checked_at"]).replace("Z", "+00:00")
        )
        future = (checked + dt.timedelta(days=1)).isoformat()
        cases = (
            ("not-a-date", "Invalid isoformat string"),
            (future, "invalid or future commit timestamp"),
            ("2026-09-30T00:00:00", "invalid or future commit timestamp"),
        )
        for value, message in cases:
            with self.subTest(value=value):
                audit = copy.deepcopy(self.audit)
                audit["repositories"][0]["last_commit_at"] = value
                errors = self.check(audit=audit)
                self.assertTrue(any(record["repository"] in e and message in e for e in errors), errors)

    def test_unavailable_source_has_no_invented_commit(self):
        record = {
            "repository": "https://example.org/owner/unavailable",
            "generation": "unknown", "activity": "unverified",
            "source": "https://example.org/owner/unavailable", "note": "Synthetic unavailable source.",
        }
        self.audit["repositories"].append(record)
        text = self.text + "\n## Source unavailable at the last check\n\n- [Example](https://example.org/owner/unavailable) · **unknown, unverified** · Synthetic fixture.\n"
        self.assertEqual(self.check(text=text), [])
        record["commit"] = "a" * 40
        self.assertTrue(any("unverified source" in e for e in self.check(text=text)))

    def test_app_feature_claims_have_primary_evidence(self):
        apps = {"whitenoise-android", "whitenoise-ios", "whitenoise-mac", "whitenoise-linux",
                "mdk", "Scramble", "amethyst", "Haven-App", "marmots-web-chat",
                "bitchat-to-sonar", "whistle", "mafrend-zapstore", "pika", "marmota",
                "tubestr-v2", "fmdtr-android"}
        for name in apps:
            with self.subTest(name=name):
                record = next(r for r in self.audit["repositories"] if r["repository"].endswith("/" + name))
                self.assertTrue(record["feature_evidence"])
                self.assertTrue(any(record["commit"] in url for url in record["feature_evidence"]))

    def test_feature_evidence_cannot_be_mutable_or_empty(self):
        for value in ([], ["https://github.com/DavidGershony/Scramble/blob/master/README.md"], [None]):
            with self.subTest(value=value):
                audit = copy.deepcopy(self.audit)
                audit["repositories"][1]["feature_evidence"] = value
                self.assertTrue(any("feature evidence" in e for e in self.check(audit=audit)))

    def test_features_and_contact_are_useful_without_promoting_roadmap(self):
        for phrase in ("voice dictation", "chat export", "scriptable JSON", "offline Bluetooth",
                       "low-battery alerts", "time-limited location", "parent-managed child profiles",
                       "https://t.me/destme7"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.text)
        self.assertNotIn("Voice & video calls", self.text)
        self.assertIn("encrypted sharing and sync are unfinished", self.text)

    def test_active_entry_cannot_be_hidden_in_legacy_section(self):
        text = self.text.replace("## Supporting tools · recently updated", "## No recent public commits")
        self.assertTrue(any("wrong section" in e for e in self.check(text=text)))

    def test_v1_entries_stay_in_the_archive(self):
        bennu = next(l for l in self.text.splitlines() if l.startswith("- [Bennu]"))
        pika = next(l for l in self.text.splitlines() if l.startswith("- [Pika]"))
        for line, heading in ((bennu, "### Apps\n"), (pika, "## No recent public commits\n")):
            with self.subTest(entry=line[:12]):
                text = self.text.replace(line + "\n", "").replace(heading, heading + "\n" + line + "\n", 1)
                self.assertTrue(any("wrong section" in e for e in self.check(text=text)))

    def test_duplicate_entry_is_rejected(self):
        line = next(l for l in self.text.splitlines() if l.startswith("- [Pika]"))
        self.assertTrue(any("duplicate entry" in e for e in self.check(text=self.text + "\n" + line)))

    def test_window_is_fixed_at_ninety_days(self):
        self.audit["activity_window_days"] = 365
        self.assertTrue(self.check())

    def test_canonical_duplicate_with_trailing_slash_is_rejected(self):
        line = next(l for l in self.text.splitlines() if l.startswith("- [Pika]"))
        alias = line.replace("/justinmoon/pika)", "/justinmoon/pika/)")
        self.assertTrue(any("duplicate canonical" in e for e in self.check(text=self.text + "\n" + alias)))

    def test_missing_generation_and_non_object_records_report_errors(self):
        for change in ("missing_generation", "not_an_object"):
            with self.subTest(change=change):
                audit = copy.deepcopy(self.audit)
                if change == "missing_generation":
                    del audit["repositories"][0]["generation"]
                else:
                    audit["repositories"][0] = None
                self.assertTrue(self.check(audit=audit))

    def test_current_readme_links_pass(self):
        self.assertEqual(catalog.check_local_links(self.text, ROOT), [])

    def test_broken_anchor_is_rejected(self):
        errors = catalog.check_local_links("[missing](#does-not-exist)", ROOT)
        self.assertTrue(any("broken README anchor" in e for e in errors))

    def test_missing_local_file_is_rejected(self):
        errors = catalog.check_local_links("[missing](docs/not-a-real-file.md)", ROOT)
        self.assertTrue(any("missing local" in e for e in errors))

    def test_historical_source_must_be_immutable_and_same_repo(self):
        record = next(r for r in self.audit["repositories"] if "historical_source" in r)
        record["historical_source"] = record["repository"] + "/tree/flutter-final"
        self.assertTrue(any("historical source" in e for e in self.check()))

    def test_gitlab_subgroups_keep_distinct_repository_identities(self):
        first = catalog.canonical_repository("https://gitlab.com/team/subgroup/first/-/tree/master")
        second = catalog.canonical_repository("https://gitlab.com/team/subgroup/second")
        self.assertEqual(first, "https://gitlab.com/team/subgroup/first")
        self.assertNotEqual(first, second)

    def test_github_archive_metadata_cannot_be_unknown(self):
        self.audit["repositories"][0]["archived"] = None
        self.assertTrue(any("archive flag" in e for e in self.check()))

    def test_caveats_stay_at_bottom(self):
        notes = self.text.index("## Notes")
        last_entry = self.text.rindex("\n- [")
        self.assertGreater(notes, last_entry)
        for phrase in ("**Checked ", "maintenance guarantee", "not interchangeable", "security endorsement"):
            with self.subTest(phrase=phrase):
                self.assertGreater(self.text.index(phrase), notes)

    def test_older_sections_are_collapsible_without_dropping_entries(self):
        self.assertEqual(self.text.count("<details>"), 4)
        self.assertEqual(self.text.count("</details>"), 4)
        records = self.audit["repositories"]
        inactive = sum(r["activity"] == "inactive" and r["generation"] != "v1" for r in records)
        inactive_v1 = sum(r["activity"] == "inactive" and r["generation"] == "v1" for r in records)
        active_v1 = sum(r["activity"] == "active" and r["generation"] == "v1" for r in records)
        archived = sum(r["activity"] == "archived" for r in records)
        self.assertEqual(self.text.count(f"<summary>{inactive} projects · last commit dates</summary>"), 1)
        self.assertIn(f"<summary>{inactive_v1} projects · last commit dates</summary>", self.text)
        self.assertIn(f"<summary>{active_v1} projects still on Marmot v1</summary>", self.text)
        self.assertIn(f"<summary>{archived} historical projects</summary>", self.text)
        self.assertEqual(self.check(), [])

    def test_overview_counts_match_v2_listings(self):
        v2 = self.text[self.text.index("## Marmot v2 · recently updated"):self.text.index("## Closed-source apps")]
        sections = {
            heading.strip(): sum(line.startswith("- [") for line in body.splitlines())
            for heading, body in (part.split("\n", 1) for part in v2.split("\n### ")[1:])
        }
        for count, label, section in (
            (sections["Apps"], "clients", "apps"),
            (sections["SDKs and libraries"], "library entries", "sdks-and-libraries"),
            (sections["Agents and automation"], "integrations", "agents-and-automation"),
        ):
            with self.subTest(section=section):
                self.assertIn(f"**{count}** [{label}](#{section})", self.text)

    def test_linux_client_platforms_match_verified_evidence(self):
        record = next(r for r in self.audit["repositories"] if r["repository"].endswith("/whitenoise-linux"))
        self.assertEqual(record["platforms"], ["Linux", "Windows", "macOS", "OpenBSD"])
        self.assertIn(record["commit"], record["platform_evidence"])
        entry = next(l for l in self.text.splitlines() if l.startswith("- [White Noise for Linux]"))
        for platform in record["platforms"]:
            self.assertIn(platform, entry)
        self.assertNotIn("FreeBSD", entry)


class IncrementalAuditTests(unittest.TestCase):
    def test_gitworkshop_repositories_remain_distinct(self):
        first = catalog.canonical_repository("https://gitworkshop.dev/cyberguy.fyi/relay.ngit.dev/mdk-odin/tree/master")
        second = catalog.canonical_repository("https://gitworkshop.dev/cyberguy.fyi/relay.ngit.dev/another-library")
        self.assertEqual(first, "https://gitworkshop.dev/cyberguy.fyi/relay.ngit.dev/mdk-odin")
        self.assertNotEqual(first, second)

    def test_incremental_entry_requires_its_own_valid_check_date(self):
        text = (ROOT / "README.md").read_text()
        audit = json.loads((ROOT / "data/catalog-audit.json").read_text())
        # Model an entry checked after the base snapshot, independently of
        # the date of the live catalog fixture.
        entry = next(r for r in audit["repositories"] if r["repository"].endswith("/mdk-odin"))
        base = dt.datetime.fromisoformat(entry["last_commit_at"].replace("Z", "+00:00")) - dt.timedelta(days=1)
        text = text.replace("**Checked " + audit["checked_at"][:10], "**Checked " + base.date().isoformat())
        audit["checked_at"] = base.isoformat()
        self.assertEqual(catalog.check_catalog(text, audit), [])
        for value in (None, (base - dt.timedelta(days=1)).isoformat(), "2100-01-01T00:00:00Z", "2026-10-08T00:00:00"):
            with self.subTest(value=value):
                changed = copy.deepcopy(audit)
                entry = next(r for r in changed["repositories"] if r["repository"].endswith("/mdk-odin"))
                if value is None:
                    del entry["checked_at"]
                else:
                    entry["checked_at"] = value
                self.assertTrue(catalog.check_catalog(text, changed))


if __name__ == "__main__":
    unittest.main()
