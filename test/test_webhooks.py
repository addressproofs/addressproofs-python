# Hand-written (kept on regeneration).
import json
import pathlib
import unittest

from addressproofs.webhooks import verify_webhook

SECRET = "whsec_test_secret"
T = 1797333690
BODY = '{"id":"whd_test1","type":"webhook.test","created":1797333690,"data":{}}'
HEADER = "t=1797333690,v1=665efab2b3f3b4deb243ecb0486b959fa4da9d5dac173d52cf1f17d8ac1bc8c7"


class TestVerifyWebhook(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(verify_webhook(BODY, HEADER, SECRET, now=T))
        self.assertTrue(verify_webhook(BODY.encode(), HEADER, SECRET, now=T))

    def test_rejects(self):
        self.assertFalse(verify_webhook(BODY + " ", HEADER, SECRET, now=T))
        self.assertFalse(verify_webhook(BODY, HEADER, "nope", now=T))
        self.assertFalse(verify_webhook(BODY, HEADER, SECRET, now=T + 301))
        self.assertFalse(verify_webhook(BODY, None, SECRET, now=T))
        self.assertFalse(verify_webhook(BODY, "t=x,v1=y", SECRET, now=T))


if __name__ == "__main__":
    unittest.main()
