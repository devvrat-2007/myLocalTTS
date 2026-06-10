# myLocalTTS 🎙️

A lightweight, completely local, and private Text-to-Speech (TTS) web application. Powered by Python, FastAPI, and the `supertonic` engine, this app generates high-quality audio in English and Hindi directly on your machine — no internet connection required after the initial setup.

## ✨ Features

- **100% Local & Private:** Your text is processed entirely on your machine. Zero API calls, zero rate limits, and complete data privacy.
- **Bilingual Support:** High-quality voice synthesis for English (`en`) and Hindi (`hi`).
- **Clean Web UI:** A modern, minimal, and responsive web interface to generate and play audio instantly.
- **Lightning Fast:** Uses ONNX runtime under the hood for incredibly fast audio generation, even on standard CPUs.

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI, Uvicorn
- **TTS Engine:** [Supertonic](https://pypi.org/project/supertonic/)
- **Frontend:** Vanilla HTML5, CSS, and JavaScript

## 🚀 Getting Started

Follow these steps to get the project running locally on your machine.

### Prerequisites

- Python 3.8 or higher
- Git

### Installation

1. **Clone the repository:**

```bash
git clone git@github.com:devvrat-2007/myLocalTTS.git
cd myLocalTTS
```

2. **Create and activate a virtual environment (recommended):**

macOS / Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

3. **Install the dependencies:**

```bash
pip install fastapi uvicorn supertonic
```

### Running the App

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Then open your browser and navigate to:

```
http://localhost:8000
```

### ⚠️ Important Note on First Run

The very first time you generate audio, the `supertonic` engine will automatically download the necessary AI model files (~100 MB). This requires an internet connection and may take a minute. Once downloaded, the app runs entirely offline.

## 📂 Project Structure

```
myLocalTTS/
│
├── main.py          # FastAPI backend
├── index.html       # Frontend UI (served by the backend)
├── README.md        # Project documentation
└── .gitignore       # Ignored files (venv, temporary audio, etc.)
```

## 🤝 Contributing

Feel free to fork this project, open issues, or submit pull requests for bugs and feature suggestions.

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
