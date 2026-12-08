import os
from dotenv import load_dotenv
from huggingface_hub import ModelCard

load_dotenv()

token = os.environ["HF_TOKEN"]

card = ModelCard.load("model_card.md")

card.push_to_hub(
    "NikitaKharaim/exo-chap2",
    token=token
)
