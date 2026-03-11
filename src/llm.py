import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pydantic.types import SecretStr

load_dotenv()

token = os.getenv("PROVIDER_TOKEN")
url = os.getenv("PROVIDER_URL")
model = os.getenv("PROVIDER_MODEL")
assert token, "PROVIDER_TOKEN is not set"
assert url, "PROVIDER_URL is not set"
assert model, "PROVIDER_MODEL is not set"

model = ChatOpenAI(model=model, api_key=SecretStr(token), base_url=url, temperature=0)

__all__ = ["model"]
