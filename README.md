# Emotion Detector using Watson NLP and Flask

A Flask-based web application that uses the Watson NLP Library to detect emotions in text.

## Features

- Detects five emotions: **anger**, **disgust**, **fear**, **joy**, and **sadness**
- Identifies the **dominant emotion** in the given text
- RESTful API endpoint for emotion analysis
- Error handling for invalid or blank input

## Project Structure

```
emotion_detector_project/
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
├── server.py
├── test_emotion_detection.py
└── README.md
```

## Installation

```bash
pip install flask requests
```

## Usage

### Running the Server

```bash
python server.py
```

The application will be available at `http://localhost:5000`.

### API Endpoint

**GET** `/emotionDetector?textToAnalyze=<your text>`

### Running Unit Tests

```bash
python -m unittest test_emotion_detection.py
```

### Running PyLint

```bash
pylint server.py
```

## Technologies Used

- **Python 3**
- **Flask** — Web framework
- **Watson NLP Library** — Emotion analysis API
- **unittest** — Test framework
