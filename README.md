# 🦖 Smile-to-Jump Dino Game

An interactive clone of the classic Chrome Dinosaur game where you jump by **smiling at your webcam**! 

Built with **Python**, **OpenCV** (computer vision / smile detection), and **Pygame** (2D game engine).

## ✨ Features
- **Real-Time Facial Detection**: Tracks face and smile using OpenCV Haar Cascades.
- **Rising-Edge Jump Trigger**: Ensures one smile equals one clean jump.
- **Classic Gameplay**: Increasing speed, randomized cacti obstacles, and score tracking.

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/scrymgeor/smile-to-jump.git
   cd smile-to-jump
2. **Set up a virtual environment:**
    python -m venv venv
    #On Windows:
    .\venv\Scripts\actiavte
    #On Mac/Linux
    source venv/bin/activate
3. **Install teh dependencies:**
    pip install -r requirements.txt
2. **Run the game:**
    python smile_to_jump_v0.py