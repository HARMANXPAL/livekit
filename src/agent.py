import logging
from interrupt_handler import InterruptHandler

class AI_Agent:
    def __init__(self):
        self.is_speaking = False
        self.handler = InterruptHandler()

    async def on_transcription(self, event):
        decision = self.handler.process(
            text=event.text,
            confidence=event.confidence,
            agent_is_speaking=self.is_speaking
        )

        logging.info(f"[DEBUG] Transcript: '{event.text}' → Decision: {decision}")

        if decision == "ignore_low_conf":
            return

        if decision == "ignore_filler":
            logging.info("Ignored filler while agent speaking.")
            return

        if decision == "interrupt_agent":
            logging.info("Real interruption → stopping TTS.")
            await self.stop_speaking()
            return

        if decision == "user_valid":
            logging.info("User speech OK.")
            await self.handle_user_input(event.text)

    async def stop_speaking(self):
        logging.info("Agent TTS stopped.")
        self.is_speaking = False

    async def handle_user_input(self, text):
        logging.info(f"User said: {text}")
