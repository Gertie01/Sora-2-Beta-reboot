# Sora 2 / MiniMax-H3 Local Generator

This project provides a Gradio interface for the MiniMax-H3 video generation model.

## Features
- **Resolution**: Supports 19:6 aspect ratio.
- **Duration**: Fixed 15-second outputs.
- **Characters**: Reference up to 10 specific characters with images and text.
- **Library**: Local persistent storage for all generated videos.
- **Model**: Local inference using [MiniMax-H3](https://huggingface.co/MiniMaxAI/MiniMax-H3).

## Setup
1. Install dependencies: `pip install -r requirements.txt` 
2. Run the application: `python app.py` 

## License
Apache License 2.0