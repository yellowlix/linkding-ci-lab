from django.urls import reverse

from bookmarks.tests.helpers import BookmarkFactoryMixin, LinkdingApiTestCase


class TestTitleEdit(LinkdingApiTestCase, BookmarkFactoryMixin):
    def test_preserves_tags(self):
        self.authenticate()
        expected = ["Test", "性能优化", "ひらがな", "Ｔest"]
        item = self.setup_bookmark(
            title="Before", tags=[self.setup_tag(name=n) for n in expected]
        )
        url = reverse("linkding:bookmark-detail", args=[item.pk])
        self.assertCountEqual(item.tag_names, expected)

        payload = self.get(url).json()
        payload["title"] = "After"
        self.put(url, payload)

        item.refresh_from_db()
        self.assertEqual(item.title, "After")
        self.assertCountEqual(item.tag_names, expected)
