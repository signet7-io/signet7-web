from __future__ import annotations

import re
import unittest

from tests.site_html import ROOT, home_page_markup, root_html_pages


class CountyPublicSectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.home = home_page_markup()
        cls.pages = {p.name: p.read_text(encoding="utf-8") for p in root_html_pages()}
        cls.public = cls.pages["public-sector.html"]

    def test_home_links_public_sector_in_nav_and_body(self) -> None:
        self.assertIn('href="/public-sector">Public sector</a>', self.home)
        self.assertIn("Counties and public agencies", self.home)
        self.assertIn("Check an email now", self.home)
        self.assertIn("https://verify.signet7.io/email/verify", self.home)
        self.assertIn("Signet7 puts a cryptographic seal on email.", self.home)

    def test_no_wrongs_revenged_on_brochure_pages(self) -> None:
        for name, html in self.pages.items():
            with self.subTest(page=name):
                self.assertNotIn("All wrongs revenged", html)
        outlook = (ROOT / "outlook" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("All wrongs revenged", outlook)

    def test_public_sector_county_evaluation_not_pilot(self) -> None:
        self.assertIn("County evaluation offer", self.public)
        self.assertIn("vendor bank-detail changes", self.public)
        self.assertIn("no automatic conversion", self.public.lower())
        self.assertIn("sales@signet7.io", self.public)
        self.assertNotIn('href="pilot"', self.public)

    def test_public_sector_records_and_accessibility(self) -> None:
        self.assertIn('id="records"', self.public)
        self.assertIn("Public records and data handling", self.public)
        self.assertIn("not legal advice", self.public.lower())
        self.assertIn('href="providers"', self.public)
        self.assertIn('href="accessibility"', self.public)
        self.assertIn("data-table-stack", self.public)
        self.assertNotIn("What Signet7 publishes today", self.public)
        self.assertNotIn("repeats facts already", self.public.lower())
        self.assertNotIn("samuel.sanderson@", self.public)
        self.assertNotIn("/api/v1/privacy", self.public)
        accessibility = self.pages.get("accessibility.html") or (
            ROOT / "accessibility.html"
        ).read_text(encoding="utf-8")
        self.assertIn("WCAG 2.1 level AA", accessibility)
        self.assertIn("No VPAT is published yet", accessibility)
        self.assertIn("Accessibility on signet7.io", accessibility)
        self.assertIn("sales@signet7.io", accessibility)
        self.assertIn('href="feedback">Feedback</a>', accessibility)
        self.assertNotIn("customerservice@signet7.io", accessibility)
        self.assertNotIn("samuel.sanderson@", accessibility)
        self.assertNotIn("Images and motion", accessibility)
        self.assertNotIn("Free email check", accessibility)
        self.assertNotIn("unit tests", accessibility.lower())
        self.assertNotIn("brochure pages", accessibility.lower())
        self.assertNotIn("This page states only", accessibility)

    def test_public_sector_tables_stack_on_phones(self) -> None:
        css = (ROOT / "assets" / "site.css").read_text(encoding="utf-8")
        self.assertIn(".data-table.data-table-stack", css)
        self.assertIn("attr(data-label)", css)

    def test_inner_nav_includes_public_sector(self) -> None:
        product = self.pages["product.html"]
        nav = product.split('<nav class="site-nav"', 1)[1].split("</nav>", 1)[0]
        self.assertIn('href="/public-sector">Public sector</a>', nav)

    def test_product_programs_typo_fixed_and_no_preformation_plates(self) -> None:
        for name in ("product.html", "programs.html"):
            html = self.pages[name]
            with self.subTest(page=name):
                self.assertNotIn("a few the work emails", html)
                self.assertNotIn("blueprint-plate", html)

    def test_footers_link_accessibility(self) -> None:
        for name in ("product.html", "public-sector.html", "accessibility.html"):
            footer = self.pages[name].split("<footer", 1)[1]
            self.assertIn('href="accessibility">Accessibility</a>', footer)

    def test_akasha_mobile_keeps_header_verify(self) -> None:
        css = (ROOT / "assets" / "akasha" / "akasha.css").read_text(encoding="utf-8")
        block = css.split("@media (max-width: 1179px)", 1)[1].split("}", 3)
        mobile = "@media (max-width: 1179px)" + block[0] + "}" + block[1] + "}"
        self.assertNotRegex(mobile, r"\.actions\s+\.verify\s*,\s*\n\s*\.actions\s+\.register")