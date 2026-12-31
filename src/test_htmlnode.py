import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_to_html_props(self):
        node = HTMLNode(
            "p1",
            "Hello, world!",
            None,
            {"class": "youtube", "href": "https://youtube.com"},
        )
        self.assertEqual(
            node.props_to_html(),
            ' class="youtube" href="https://youtube.com"',
        )

    def test_values(self):
        node = HTMLNode(
            "p2",
            "Kirko Chainz",
        )
        self.assertEqual(
            node.tag,
            "p2",
        )
        self.assertEqual(
            node.value,
            "Kirko Chainz",
        )
        self.assertEqual(
            node.children,
            None,
        )
        self.assertEqual(
            node.props,
            None,
        )

    def test_repr(self):
        node = HTMLNode(
            "p",
            "Skol",
            None,
            {"team": "vikings"},
        )
        self.assertEqual(
            node.__repr__(),
            "HTMLNode(p, Skol, children: None, {'team': 'vikings'})",
        )

