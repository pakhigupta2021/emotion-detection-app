import unittest

from EmotionDetection.emotion_detection import emotion_detector


class TestEmotionDetector(unittest.TestCase):

    def test_emotion_detector(self):

        result = emotion_detector(
            "I am glad this happened"
        )

        self.assertIsNotNone(result)


if __name__ == '__main__':
    unittest.main()