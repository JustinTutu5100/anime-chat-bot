# HoloMind

HoloMind is a CLI-based anime chatbot designed for fans to chat, and generate anime-style images in one place. It offers a more personal experience by allowing users to teach the bot new characters, anime, or quotes.

## Features

1. **Anime Chatbot** – Chat with the bot about characters, quotes and animes.
2. **Image Generation** – Request anime-style images using `image: <prompt>`, generated via api .
3. **SQL Database** – Stores chat history and generated images for future reference.
4. **CLI Interface** – Fully runs in the terminal; users can chat or generate images.
5. **Extensible Design** – Easily expandable with more anime data, better recommendations, or a future web version.

## Usage

- Chat with the bot about anime topics.
- Request anime-style images with `image: <prompt>`.
- Ask for anime descriptions with `tell me about <anime>`.
- Teach the bot new characters, anime, or quotes if missing.

## Technology Stack

- Python for chatbot logic
- SQLite for storing chats and images
- APIs for anime-style image generation
- Command Line Interface (CLI) for interaction

## Rationale & Methodology

Anime fans often want an interactive, fun platform for chatting, recommendations, and image generation. Existing tools are either text-only or image-only and lack memory. This project uses Python for chatbot logic, SQLite for storing chats/images, and APIs for anime-style image generation. The CLI enables users to chat, generate images, and view history efficiently.

## Installation

# Clone the repository
git clone https://github.com/your-username/holomind.git
cd holomind

# Install dependencies
pipenv install

# Activate the virtual environment
pipenv shell

# Start the chatbot
python -m cli.main

## Contributing

Contributions are welcome! You can add new anime data, improve recommendations, or extend features for future web integration.

## Created by Justin Tutu
imeisha weeu
# demo 

[HoloMind Demo Video](https://www.dropbox.com/scl/fi/rz9njymitjr2shis922mt/README.md-anime-chat-bot-WSL_-Ubuntu-22.04-Visual-Studio-Code-2025-08-30-23-07-04.mp4?rlkey=89drml1ed3v46gm8aa94w8gde&st=d9c45leq&dl=0)
