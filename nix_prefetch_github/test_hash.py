from unittest import TestCase

from nix_prefetch_github.hash import (
    SriHash,
    is_commit_hash,
    is_sha1_hash,
    is_sha256_hash,
)


class SriHashTests(TestCase):
    def test_that_hash_function_and_digest_can_be_extracted_from_valid_sri_hashes(
        self,
    ) -> None:
        examples = [
            (
                "sha384-H8BRh8j48O9oYatfu5AZzq6A9RINhZO5H16dQZngK7T62em8MUt1FLm52t+eX6xO",
                "sha384",
                "H8BRh8j48O9oYatfu5AZzq6A9RINhZO5H16dQZngK7T62em8MUt1FLm52t+eX6xO",
            ),
            (
                "sha512-Q2bFTOhEALkN8hOms2FKTDLy7eugP2zFZ1T8LCvX42Fp3WoNr3bjZSAHeOsHrbV1Fu9/A0EzCinRE7Af1ofPrw==",
                "sha512",
                "Q2bFTOhEALkN8hOms2FKTDLy7eugP2zFZ1T8LCvX42Fp3WoNr3bjZSAHeOsHrbV1Fu9/A0EzCinRE7Af1ofPrw==",
            ),
            (
                "sha384-H8BRh8j48O9oYatfu5AZzq6A9RINhZO5H16dQZngK7T62em8MUt1FLm52t+eX6xO?fakeoption",
                "sha384",
                "H8BRh8j48O9oYatfu5AZzq6A9RINhZO5H16dQZngK7T62em8MUt1FLm52t+eX6xO",
            ),
        ]
        for example, expected_algorithm, expected_digest in examples:
            with self.subTest(example):
                sri = SriHash.from_text(example)
                assert sri.hash_function == expected_algorithm
                assert sri.digest == expected_digest

    def test_that_options_are_extracted_from_valid_hashes(self) -> None:
        examples = [
            (
                "sha384-H8BRh8j48O9oYatfu5AZzq6A9RINhZO5H16dQZngK7T62em8MUt1FLm52t+eX6xO",
                [],
            ),
            (
                "sha384-H8BRh8j48O9oYatfu5AZzq6A9RINhZO5H16dQZngK7T62em8MUt1FLm52t+eX6xO?fakeoption",
                ["fakeoption"],
            ),
        ]
        for example, expected_options in examples:
            with self.subTest(example):
                sri = SriHash.from_text(example)
                assert expected_options == sri.options

    def test_that_hash_with_options_can_be_displayed_correctly(self) -> None:
        examples = [
            "sha384-H8BRh8j48O9oYatfu5AZzq6A9RINhZO5H16dQZngK7T62em8MUt1FLm52t+eX6xO",
            "sha384-H8BRh8j48O9oYatfu5AZzq6A9RINhZO5H16dQZngK7T62em8MUt1FLm52t+eX6xO?fakeoption",
        ]
        for example in examples:
            with self.subTest(example):
                sri = SriHash.from_text(example)
                assert str(sri) == example

    def test_that_with_invalid_format_raise_value_error(self) -> None:
        examples = [
            "",
            "abc",
        ]
        for example in examples:
            with self.subTest(example):
                with self.assertRaises(ValueError):
                    SriHash.from_text(example)


class CommitHashTests(TestCase):
    VALID_SHA1 = "4840fbf9ebd246d334c11335fc85747013230b05"
    VALID_SHA256 = "997a72ecb387ff8b455a5fb60b100c752eebc48c5c78d50fb797765d8e9e43d6"

    def test_is_sha1_hash_accepts_valid_sha1_hashes(self) -> None:
        examples = [
            self.VALID_SHA1,
            "0" * 40,
            "f" * 40,
        ]
        for example in examples:
            with self.subTest(example=example):
                self.assertTrue(is_sha1_hash(example))

    def test_is_sha1_hash_rejects_invalid_strings(self) -> None:
        examples = [
            "",
            "HEAD",
            "a" * 39,
            "a" * 41,
            "a" * 64,
            self.VALID_SHA256,
            "A" * 40,
            "g" * 40,
            " " + "a" * 40,
            "a" * 40 + " ",
            "a" * 40 + "\n",
        ]
        for example in examples:
            with self.subTest(example=example):
                self.assertFalse(is_sha1_hash(example))

    def test_is_sha256_hash_accepts_valid_sha256_hashes(self) -> None:
        examples = [
            self.VALID_SHA256,
            "0" * 64,
            "f" * 64,
        ]
        for example in examples:
            with self.subTest(example=example):
                self.assertTrue(is_sha256_hash(example))

    def test_is_sha256_hash_rejects_invalid_strings(self) -> None:
        examples = [
            "",
            "HEAD",
            "a" * 40,
            self.VALID_SHA1,
            "a" * 63,
            "a" * 65,
            "A" * 64,
            "g" * 64,
            " " + "a" * 64,
            "a" * 64 + " ",
            "a" * 64 + "\n",
        ]
        for example in examples:
            with self.subTest(example=example):
                self.assertFalse(is_sha256_hash(example))

    def test_is_commit_hash_accepts_sha1_and_sha256_hashes(self) -> None:
        examples = [
            self.VALID_SHA1,
            self.VALID_SHA256,
            "0" * 40,
            "f" * 64,
        ]
        for example in examples:
            with self.subTest(example=example):
                self.assertTrue(is_commit_hash(example))

    def test_is_commit_hash_rejects_invalid_strings(self) -> None:
        examples = [
            "",
            "HEAD",
            "a" * 39,
            "a" * 41,
            "a" * 63,
            "a" * 65,
            "a" * 104,
            "A" * 40,
            "A" * 64,
            "g" * 40,
            "g" * 64,
            "a" * 40 + "\n",
            "a" * 64 + "\n",
        ]
        for example in examples:
            with self.subTest(example=example):
                self.assertFalse(is_commit_hash(example))
