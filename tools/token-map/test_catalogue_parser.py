"""Synthetic token catalogue parser tests."""

import unittest

from generate import HEADER, parse


def catalogue(token, grade):
    return "\n".join([
        "### Example family",
        "| " + " | ".join(HEADER) + " |",
        "| " + " | ".join(["---"] * len(HEADER)) + " |",
        f"| Example build | {token} | {grade} | [{grade}@example] Example evidence |"
        " Example platform | example-role | | |",
    ])


class TokenCatalogueParserTests(unittest.TestCase):
    def test_requires_nonempty_known_token(self):
        for token in ("", "   ", "``"):
            with self.subTest(token=token):
                with self.assertRaisesRegex(ValueError, "token must be one exact ASCII value"):
                    parse(catalogue(token, "L"))

    def test_accepts_exact_token_and_explicit_missing_states(self):
        for raw, grade, token, state in (
            ("`Example01`", "L", "Example01", "known"),
            ("`unknown`", "U", "", "unresolved"),
            ("`none`", "-", "", "none"),
        ):
            with self.subTest(raw=raw):
                [row] = parse(catalogue(raw, grade))
                self.assertEqual((row["token"], row["state"]), (token, state))
