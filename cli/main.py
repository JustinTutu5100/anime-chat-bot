from services.data_service import init_db, seed_data
from services.chat_service import ChatService

def generate_anime_image(prompt: str) -> str:
    """
    Fake image generator for testing.
    Returns a fake clickable URL based on the prompt.
    """
    return f"https://anime-image.com/{prompt.replace(' ', '_')}.png"


BOT_EMOJI = "🤖"
USER_EMOJI = "🧑"
IMAGE_EMOJI = "🖼️"
FAIL_EMOJI = "❌"
GOODBYE_EMOJI = "👋"

def main():
    print(f"{BOT_EMOJI} Welcome to Anime MiniGPT!")
    print(f"{BOT_EMOJI} Type 'exit' to quit the chat.")
    print(f"{BOT_EMOJI} Type 'image: <your prompt>' to generate an anime image.\n")

    
    init_db()
    seed_data()

    chat = ChatService()

    while True:
        
        user_input = input(f"{USER_EMOJI} You: ")

        if user_input.lower() in ["exit", "quit"]:
            print(f"{BOT_EMOJI} Bot: Goodbye {GOODBYE_EMOJI}")
            break

        
        if user_input.lower().startswith("image:"):
            prompt = user_input[len("image:"):].strip()
            url = generate_anime_image(prompt)
            if url:
                print(f"{BOT_EMOJI} Bot: {IMAGE_EMOJI} Image generated! Check it here: {url}")
            else:
                print(f"{BOT_EMOJI} Bot: {FAIL_EMOJI} Failed to generate image.")
            continue

        
        response = chat.generate_response(user_input)
        if response:
            print(f"{BOT_EMOJI} Bot: {response}")

if __name__ == "__main__":
    main()
