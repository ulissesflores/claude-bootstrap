"""`extract_metadata.py` (citation-management skill): which host a URL belongs to.

The script reads the identifier out of a DOI, PubMed or arXiv link. It must decide by the
host name, not by a substring of the URL: `doi.org.example.com` and `example.com/doi.org`
are not doi.org. This is the fix for three CodeQL alerts (`py/incomplete-url-substring-sanitization`).
"""

from __future__ import annotations

import importlib.util
import sys
import types
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = (
    REPO_ROOT
    / "claude_bootstrap"
    / "templates"
    / "profiles"
    / "academic"
    / "skills"
    / "citation-management"
    / "scripts"
    / "extract_metadata.py"
)


@pytest.fixture(scope="module")
def extractor():
    # The URL parser does not touch the network; only `requests` has to be importable.
    if importlib.util.find_spec("requests") is None:
        sys.modules.setdefault("requests", types.ModuleType("requests"))
    spec = importlib.util.spec_from_file_location("extract_metadata_under_test", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.MetadataExtractor.__new__(mod.MetadataExtractor)


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://doi.org/10.1038/s41586-021-03819-2", ("doi", "10.1038/s41586-021-03819-2")),
        ("https://dx.doi.org/10.1038/s41586-021-03819-2", ("doi", "10.1038/s41586-021-03819-2")),
        ("https://pubmed.ncbi.nlm.nih.gov/34265844/", ("pmid", "34265844")),
        ("https://www.ncbi.nlm.nih.gov/pubmed/34265844", ("pmid", "34265844")),
        ("https://arxiv.org/abs/2103.14030", ("arxiv", "2103.14030")),
        ("https://www.arxiv.org/abs/2103.14030", ("arxiv", "2103.14030")),
    ],
)
def test_real_hosts_are_recognised(extractor, url, expected):
    assert extractor._parse_url(url) == expected


@pytest.mark.parametrize(
    "url",
    [
        "https://doi.org.example.com/10.1038/s41586-021-03819-2",
        "https://notdoi.org/10.1038/s41586-021-03819-2",
        "https://example.com/doi.org/10.1038/s41586-021-03819-2",
        "https://pubmed.ncbi.nlm.nih.gov.example.com/34265844/",
        "https://example.com/?u=ncbi.nlm.nih.gov/pubmed/34265844",
        "https://arxiv.org.example.com/abs/2103.14030",
        "https://example.com/arxiv.org/abs/2103.14030",
    ],
)
def test_lookalike_hosts_are_not_taken_for_the_real_one(extractor, url):
    kind, _ = extractor._parse_url(url)
    assert kind in {"url", "doi"}
    # "doi" is only allowed through the last rule (a DOI written in the URL), never through the host
    if kind == "doi":
        assert extractor._parse_url(url)[1].startswith("10.") and "/" in extractor._parse_url(url)[1]
        assert "example.com" not in extractor._parse_url(url)[1].split("/")[0]
