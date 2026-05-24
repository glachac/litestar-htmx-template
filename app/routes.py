from __future__ import annotations
from typing import Annotated
import random
from litestar import Router, get, post
from litestar.enums import RequestEncodingType
from litestar.response import Template
from litestar.params import Body
from .external_api import fetch_todo

WORDS = ["python", "litestar", "htmx", "async", "template"]


@get("/", sync_to_thread=False)
def index() -> Template:
    return Template("index.html", context={})


@get("/word", sync_to_thread=False)
def get_word() -> Template:
    return Template("word.html", context={"word": random.choice(WORDS)})


@get("/todo")
async def todo() -> dict:
    return await fetch_todo()

@post("/submit-word", sync_to_thread=False)
def submit_word(
    data: Annotated[dict[str, str], Body(media_type=RequestEncodingType.URL_ENCODED)],
) -> Template:
    word = data.get("word", "")
    return Template("form_result.html", context={"word": word})

routes = Router(
    path="/",
    route_handlers=[index, get_word, todo, submit_word],
)
