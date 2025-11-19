import unittest
from src.interrupt_handler import InterruptHandler

class TestInterruptHandler(unittest.TestCase):

    def setUp(self):
        self.h = InterruptHandler()

    def test_ignore_filler_while_speaking(self):
        self.assertEqual(
            self.h.process("umm", 0.9, True),
            "ignore_filler"
        )

    def test_interrupt_real_speech(self):
        self.assertEqual(
            self.h.process("stop please", 0.9, True),
            "interrupt_agent"
        )

    def test_accept_when_agent_not_speaking(self):
        self.assertEqual(
            self.h.process("umm", 0.9, False),
            "user_valid"
        )

    def test_low_confidence(self):
        self.assertEqual(
            self.h.process("hello", 0.1, True),
            "ignore_low_conf"
        )


if __name__ == "__main__":
    unittest.main()
