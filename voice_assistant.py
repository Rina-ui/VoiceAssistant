import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface
from elevenlabs.types import ConversationConfig

# Charger les variables d'environnement
load_dotenv()
API_KEY = os.getenv("API_KEY")
AGENT_ID = os.getenv("AGENT_ID")

username = "Rina"
schedule = "Dance class at 10 AM, Meeting at 2 PM, Gym at 6 PM"

prompt = f"You are a helpful assistant. Here is the schedule of {username}: {schedule}"
first_message = f"Hello {username}, how can I assist you today?"

# Override de la config de conversation
conversation_override = {
    "agent": {
        "prompt": {
            "prompt": prompt
        },
        "first_message": first_message
    }
}

# Créer la configuration sans utiliser extra_body
config = ConversationConfig(
    conversation_config_overrides=conversation_override
)

# Initialiser le client ElevenLabs
client = ElevenLabs(api_key=API_KEY)

# Fonctions de callback
def print_agent_response(response):
    print(f"Agent: {response}")

def print_interrupted_response(original, corrected):
    print(f"Agent interrompu: {corrected}")

def print_user_transcript(transcript):
    print(f"User: {transcript}")

# Créer la conversation
conversation = Conversation(
    client=client,
    agent_id=AGENT_ID,
    config=config,
    requires_auth=True,
    audio_interface=DefaultAudioInterface(),
    callback_agent_response=print_agent_response,
    callback_agent_response_correction=print_interrupted_response,
    callback_user_transcript=print_user_transcript,
)

# Démarrer la session
conversation.start_session()
