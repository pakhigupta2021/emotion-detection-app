from flask import Flask
from flask import request
from flask import render_template

from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/emotionDetector')
def detect_emotion():

    text_to_analyze = request.args.get(
        'textToAnalyze'
    )

    response = emotion_detector(
        text_to_analyze
    )

    if response['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    formatted_response = (
        f"For the given statement, "
        f"the system response is "
        f"'anger': {response['anger']}, "
        f"'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, "
        f"'joy': {response['joy']}, "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is "
        f"{response['dominant_emotion']}."
    )

    return formatted_response


if __name__ == '__main__':
    app.run(debug=True)