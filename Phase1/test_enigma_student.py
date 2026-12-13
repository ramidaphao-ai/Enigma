import unittest
from enigma import Plugboard, Rotor, ROTOR_SPECS, make_machine

class TestEnigma(unittest.TestCase):
    def test_plugboard(self):
        board = Plugboard(("AB", "CD"))
        self.assertEqual(board.swap(0), 1)
        self.assertEqual(board.swap(1), 0)

    def test_invalid_plugboard(self):
        with self.assertRaises(ValueError):
            Plugboard(("AB", "AC"))

    def test_rotor_advance(self):
        rotor = Rotor("I", *ROTOR_SPECS["I"], "Z")
        rotor.advance()
        self.assertEqual(rotor.position, "A")

    def test_invalid_position(self):
        rotor = Rotor("I", *ROTOR_SPECS["I"])
        with self.assertRaises(ValueError):
            rotor.position = "123"

    def test_forward_backward(self):
        rotor = Rotor("I", *ROTOR_SPECS["I"])
        for i in range(26):
            self.assertEqual(rotor.backward(rotor.forward(i)), i)

    def test_double_step(self):
        machine = make_machine(positions="ADU")
        machine.encipher_letter("A")
        self.assertEqual(machine.positions, "ADV")
        machine.encipher_letter("A")
        self.assertEqual(machine.positions, "AEW")
        machine.encipher_letter("A")
        self.assertEqual(machine.positions, "BFX")

    def test_nonletters(self):
        machine = make_machine()
        result = machine.process_text("Hello World!")
        self.assertEqual(result, "ILBDAAMTAZ")

    def test_round_trip(self):
        machine1 = make_machine(positions="MCK", pairs=("AB", "CD"))
        encrypted = machine1.process_text("HELLO")
        machine2 = make_machine(positions="MCK", pairs=("AB", "CD"))
        decrypted = machine2.process_text(encrypted)
        self.assertEqual(decrypted, "HELLO")


if __name__ == "__main__":
    unittest.main()