# myLocalTTS 🎙️

A lightweight, completely local, and private Text-to-Speech (TTS) web application. Powered by Python, FastAPI, and the `supertonic` engine, this app generates high-quality audio in English and Hindi directly on your machine—no internet connection required after the initial setup.

## ✨ Features

* **100% Local & Private:** Your text is processed entirely on your machine. Zero API calls, zero rate limits, and complete data privacy.
* **Bilingual Support:** High-quality voice synthesis for English (`en`) and Hindi (`hi`).
* **Clean Web UI:** A modern, minimal, and responsive web interface to generate and play audio instantly.
* **Lightning Fast:** Uses ONNX runtime under the hood for incredibly fast audio generation, even on standard CPUs.

## 🛠️ Tech Stack

* **Backend:** Python, FastAPI, Uvicorn
* **TTS Engine:** [Supertonic](https://pypi.org/project/supertonic/)
* **Frontend:** Vanilla HTML5, CSS, and JavaScript

## 🚀 Getting Started

Follow these steps to get the project running locally on your machine.

### Prerequisites

* Python 3.8 or higher installed on your system.
* Git installed.

### Installation

1. **Clone the repository:**
```bash
   git clone git@github.com:devvrat-2007/myLocalTTS.git
   cd myLocalTTS
Create and activate a virtual environment (Recommended):

macOS/Linux:

Bash
     python3 -m venv venv
     source venv/bin/activate
     ```
* **Windows:**
```bash
     python -m venv venv
     venv\Scripts\activate
     ```

3. **Install the dependencies:**
```bash
   pip install fastapi uvicorn supertonic jinja2
Running the App
Start the FastAPI server using Uvicorn:

Bash
   uvicorn main:app --reload
(Note: If your main Python file is named differently, e.g., app.py, use uvicorn app:app --reload)

Open your web browser and navigate to:
http://localhost:8000

⚠️ Important Note for the First Run:
The very first time you generate audio, the supertonic engine will automatically download the necessary AI model files (approx. 100MB). This requires an internet connection and might take a minute. Once downloaded, the app will run entirely offline forever!

📂 Project Structure
Plaintext
myLocalTTS/
│
├── main.py              # The FastAPI backend application
├── index.html           # The frontend UI (served by the backend)
├── README.md            # Project documentation
└── .gitignore           # Ignored files (venv, temporary audio files, etc.)
🤝 Contributing
Feel free to fork this project, submit pull requests, or open issues if you find bugs or want to suggest new features (like adding more languages or downloading the audio files).

📝 License
This project is open-source and available under the MIT License.
