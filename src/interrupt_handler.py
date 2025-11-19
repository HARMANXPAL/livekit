import os
import re
import logging

class InterruptHandler:
    """
    Handles interruption logic by filtering fillers during agent speech.
    """

    def __init__(self):
        self.ignored_fillers = self.load_filler_list()
        self.conf_threshold = 0.35

    def load_filler_list(self):
        env_val = os.getenv("IGNORED_FILLERS", "").strip()

        if env_val:
            return [w.strip().lower() for w in env_val.split(",")]

        return ["uh", "umm", "hmm", "haan"]

    def contains_real_speech(self, text):
        tokens = re.findall(r"\w+", text.lower())
        for token in tokens:
            if token not in self.ignored_fillers:
                return True
        return False

    def process(self, text, confidence, agent_is_speaking):
        text = text.lower().strip()
        if not text:
            return "ignore_empty"

        if confidence < self.conf_threshold:
            return "ignore_low_conf"

        if agent_is_speaking:
            if self.contains_real_speech(text):
                return "interrupt_agent"
            return "ignore_filler"

        return "user_valid"
