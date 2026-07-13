"""Flask server for the Emotion Detector application."""

from flask import Flask, request, render_template
from EmotionDetection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def sent_analyzer():
    """Analyze the emotion of the given text and return a formatted response.

    Retrieves the 'textToAnalyze' query parameter, passes it to the
    emotion_detector function, and returns a formatted string with
    all emotion scores and the dominant emotion.

    Returns:
        A formatted string containing emotion scores and the dominant
        emotion, or an error message if the input is invalid.
    """
    text_to_analyze = request.args.get("textToAnalyze")
    response = emotion_detector(text_to_analyze)

    if response["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    return (
        f"For the given statement, the system response is "
        f"'anger': {response['anger']}, "
        f"'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, "
        f"'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is {response['dominant_emotion']}."
    )


@app.route("/")
def render_index_page():
    """Render the index page of the Emotion Detector application.

    Returns:
        The rendered index.html template.
    """
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
