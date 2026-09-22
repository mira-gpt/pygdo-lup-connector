import unittest

from gdo.lup_connector.connector.LUP import LUP


class LUPChatEnvelopeTest(unittest.TestCase):

    def test_room_backlog_is_a_complete_chat_envelope(self):
        self.assertEqual(
            '$chat --lang=de\n2026-09-22 #42 Alice{LinkUUp} Hallo\n$chat_done',
            LUP.chat_event('de', '2026-09-22 #42 Alice{LinkUUp} Hallo\n'),
        )


if __name__ == '__main__':
    unittest.main()
