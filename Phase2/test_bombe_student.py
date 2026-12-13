import unittest

from bombe_starter_simplified import (
    normalize,
    crib_alignments,
    CribMenu,
    BombeSimulator,
    CandidateChecker,
)

from enigma_starter_simplified import make_machine

ORDER = ("I", "II", "III")

class TestBombeStudent(unittest.TestCase):
    def test_normalize_removes_all_nonletters(self):
        self.assertEqual(
            normalize("Meet at 06:30, Room A!"),
            "MEETATROOMA"
        )

    def test_crib_longer_than_ciphertext_has_no_alignment(self):
        self.assertEqual(
            crib_alignments("ABC", "HELLO"),
            []
        )

    def test_menu_counts_repeated_letters(self):
        menu = CribMenu("QAAZB", "HII", 1)

        degrees = menu.degrees()

        self.assertEqual(degrees["I"], 2)
        self.assertEqual(degrees["A"], 2)

    def test_menu_rejects_invalid_offset(self):
        with self.assertRaises(ValueError):
            CribMenu("ABCD", "AB", 0)

    def test_bombe_rejects_empty_crib(self):
        with self.assertRaises(ValueError):
            BombeSimulator("ABCDEFG", "!!!")

    def test_candidate_checker_detects_wrong_configuration(self):
        plaintext = "HELLOWORLD"
        ciphertext = make_machine(
            positions="ABC",
            order=ORDER
        ).process_text(plaintext)

        checker = CandidateChecker(ciphertext, plaintext, 0)

        result = checker.check(ORDER, "AAA", ())

        self.assertFalse(result["matches_crib"])

    def test_candidate_checker_accepts_correct_configuration(self):
        plaintext = "HELLOWORLD"
        ciphertext = make_machine(
            positions="ABC",
            order=ORDER
        ).process_text(plaintext)

        checker = CandidateChecker(ciphertext, plaintext, 0)

        result = checker.check(ORDER, "ABC", ())

        self.assertTrue(result["matches_crib"])
        self.assertEqual(result["plaintext"], plaintext)

if __name__ == "__main__":
    unittest.main()
