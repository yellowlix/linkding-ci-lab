# Linkding CI lab

Independent training repository based on [linkding v1.47.0](https://github.com/sissbruecker/linkding/tree/24b5ad6cc9bde497b5d1b1e86aed5a2fb7d25c2f). See LICENSE.txt for the upstream MIT license.

The Tag integrity check verifies that editing a title via a full API update preserves all original tags. This lab runs only this regression. It does not deploy the application.

## Reproduce the check

With the locked development dependencies installed and a data directory available, run:

    uv run --no-sync pytest -v --tb=short bookmarks/tests/test_tag_integrity.py::TestTitleEdit::test_preserves_tags

The assertion compares persisted tag names, including multiplicities, without relying on their order.
