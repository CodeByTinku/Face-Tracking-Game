# Face Tracking Arcade Game 🎮

A fun and interactive arcade game built with Python! Control the player by dodging falling obstacles using your face movements via a webcam. 

## Features
- **Face Tracking**: Uses OpenCV's Haar cascades to detect your face in real-time.
- **Interactive Gameplay**: Your face's horizontal movement controls the player block on the screen.
- **Progressive Difficulty**: The game speeds up and becomes harder as your score increases!
- **Zero Complex Dependencies**: Built with only `pygame` and `opencv-python`, no heavy ML models required.

## Prerequisites
Make sure you have Python 3 installed. You also need a working webcam.

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/face-tracker-game.git
cd face-tracker-game
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

3. Run the game:
```bash
python main.py
```

## How to Play
- Keep your face visible to the webcam.
- Move your head left or right to control the blue block at the bottom of the screen.
- Dodge the falling red blocks to score points.
- If you get hit, press `SPACE` to restart!
