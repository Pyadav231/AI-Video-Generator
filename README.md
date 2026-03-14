# AI Video Generator & Automation System

## Project Overview

This project is an **AI-powered video generation and automation system** that automatically creates videos from a given topic.

The system uses **Large Language Models (Groq LLM)** to generate scripts, converts the script into speech, downloads related images, and generates a complete video automatically using Python.

It also supports **automation through a scheduler**, which can generate videos automatically at a specific time.

---

# Problem Statement

Content creators and developers often face these challenges:

* Creating scripts for videos manually
* Recording voiceovers
* Finding relevant images or media
* Editing videos manually
* Generating thumbnails
* Automating repetitive content creation tasks

These steps take **a lot of time and manual effort**.

---

# Solution

This project automates the entire workflow:

```
Topic → AI Script → Voice Generation → Image Collection → Video Creation → Thumbnail Generation
```

The system eliminates manual work and automatically generates video content.

---

# Features

### AI Script Generation

Uses **Groq LLM** to automatically generate a video script from a topic.

### Text-to-Speech Voice

Converts the generated script into voice using **Google Text-to-Speech (gTTS)**.

### Automatic Image Download

Downloads random images related to the topic to use in the video.

### Video Creation

Uses **MoviePy** to combine images and voice into a final video.

### Thumbnail Generator

Automatically generates a thumbnail using **Pillow (PIL)**.

### Automated Scheduler

Uses the **schedule library** to generate videos automatically at scheduled times.

---

# System Architecture

```
Scheduler
   ↓
Topic Input
   ↓
Groq LLM Script Generator
   ↓
Text to Speech Engine
   ↓
Image Downloader
   ↓
MoviePy Video Generator
   ↓
Thumbnail Creator
   ↓
Output Video
```

---

# Project Structure

```
ai-youtube-generator
│
├── auto_post.py              # Automation scheduler
├── main.py                   # Main pipeline runner
├── script_generator.py       # AI script generation
├── voice_generator.py        # Text-to-speech generation
├── image_downloader.py       # Image downloader
├── video_creator.py          # Video creation using MoviePy
├── thumbnail_generator.py    # Thumbnail generator
├── api.py                    # FastAPI web interface
│
├── output/                   # Generated videos
├── thumbnails/               # Generated thumbnails
│
├── requirements.txt          # Project dependencies
├── .env                      # API keys (not uploaded to GitHub)
└── .gitignore
```

---

# Technologies Used

* **Python**
* **Groq API (LLM)**
* **FastAPI**
* **MoviePy**
* **gTTS (Google Text-to-Speech)**
* **Pillow (PIL)**
* **Schedule Library**

---

# Installation

Clone the repository:

```bash
git clone https://github.com/Pyadav231/ai-video-generator.git
cd ai-video-generator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

# Run the Project

Run the main pipeline:

```bash
python main.py
```

Run automated scheduler:

```bash
python auto_post.py
```

---

# Output

Generated files will be saved in:

```
output/
```

Example output:

```
output/video.mp4
thumbnails/thumb.jpg
```

---

# Future Improvements

Possible improvements:

* YouTube auto upload
* AI subtitle generation
* Background music generation
* Trending topic detection
* Web dashboard UI
* Fully automated YouTube content pipeline

---

# Learning Outcomes

This project demonstrates:

* AI API integration
* Automation workflows
* Video generation using Python
* Backend API development with FastAPI
* Scheduler-based automation
* Media processing using MoviePy

---

# Author

Pawan Kumar Yadav

---

 If you like this project, consider giving it a star on GitHub!
