import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pydantic.types import SecretStr

load_dotenv()

token = os.getenv("NANOGPT_TOKEN")
url = os.getenv("NANOGPT_URL")
assert token, "NANOGPT_TOKEN is not set"
assert url, "NANOGPT_URL is not set"

model = ChatOpenAI(
    model="zai-org/glm-5", api_key=SecretStr(token), base_url=url, temperature=0
)

__all__ = ["model"]
