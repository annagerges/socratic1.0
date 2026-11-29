import unittest
import history as hist
import prompts as prmpts

class TestSocratic(unittest.TestCase):
    def test_create_history(self):
        chat=hist.create_history()
        self.assertEqual(chat,[])

    def test_add_user_message(self):
        chat=hist.create_history()
        hist.add_user_message(chat, " What is a derivative?")

        #checks that only 1 dictionary item was added to chat
        self.assertEqual(len(chat),1)
        self.assertEqual(chat[0]["type"],"user_input")

        #checks if the the striped text input is in the history
        self.assertEqual(chat[0]["content"][0]["text"],"What is a derivative?")

    def test_add_user_message_empty(self):
        chat=hist.create_history()

        #check if the add message func throws an error w empty input
        with self.assertRaises(ValueError):
            hist.add_user_message(chat, " ")

    def test_clear_history(self):
        chat=hist.create_history()
        hist.add_user_message(chat, "Hello")
        hist.clear_history(chat)
        self.assertEqual(chat, [])

    def test_get_mode_prompt(self):
        prompt=prmpts.get_mode_prompt(" HINT")
        self.assertIsNotNone(prompt)
        self.assertIn("Beep Boop", prompt)


    def test_get_mode_prompt_invalid(self):
        self.assertIsNone(prmpts.get_mode_prompt("burrito"))

if __name__=="__main__":
    unittest.main()