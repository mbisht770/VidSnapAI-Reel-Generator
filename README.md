🎬 VidSnapAI Reel Generator

VidSnapAI Reel Generator is an AI-powered web application that automatically creates vertical short-form video reels from images and text. It combines FFmpeg for video processing and ElevenLabs Text-to-Speech for high-quality AI voiceovers, wrapped in a Flask-based backend with a simple web interface.

🚀 Key Features

📸 Upload images for reel creation

🗣️ Generate natural AI voiceovers using ElevenLabs

🎥 Automatically create vertical (1080×1920) reels

🔁 Background processing with queue-based handling

�� Smart handling of audio–video synchronization

�� Web interface built with HTML & CSS

🛠️ Tech Stack

Backend

Python

Flask

Media Processing

FFmpeg (video rendering & scaling)

AI Services

ElevenLabs Text-to-Speech API

Frontend

HTML

CSS

📁 Project Structure
VidSnapAI-Reel-Generator/
├── static/
│   ├── css/
│   ├── reels/
│   └── songs/
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── create.html
│   └── gallery.html
├── user_uploads/
├── text_to_audio.py
├── generate_process.py
├── main.py
├── config.py
├── done.txt
└── README.md

⚙️ How It Works

User uploads images and enters text

Text is converted into AI voice using ElevenLabs

FFmpeg combines images + audio into a vertical reel

Generated reels are stored and displayed in the gallery

🔐 Environment Setup

Create a config.py file:

ELEVENLABS_API_KEY = "your_api_key_here"


⚠️ This file is ignored via .gitignore for security.

▶️ Run Locally
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py


Make sure FFmpeg is installed:

ffmpeg -version

📌 Use Cases

Instagram Reels automation

YouTube Shorts generation

AI content creation tools

Media automation projects

🧩 Future Enhancements

Multiple voice selection

Background music layering

Reel templates & transitions

Cloud deployment support
