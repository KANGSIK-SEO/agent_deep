"""Builds the Strands Model that talks to Upstage's Solar API.

Upstage exposes an OpenAI-compatible chat completions endpoint, so Strands'
built-in OpenAIModel works as-is -- we just point it at Upstage's base_url.
"""

import os
from datetime import date

from strands.models.openai import OpenAIModel

# The API key in use was issued under Upstage's free-access period, which ends
# at the end of March. Hard-stop so the agent never quietly racks up charges
# on a key that was only ever meant to be free.
FREE_PERIOD_END = date(2027, 3, 31)


def build_solar_model(max_tokens: int = 1200) -> OpenAIModel:
    if date.today() > FREE_PERIOD_END:
        raise RuntimeError(
            "Upstage Solar free period ended on "
            f"{FREE_PERIOD_END.isoformat()}. Refusing to call the API to avoid "
            "unexpected charges -- update billing/model choice before removing "
            "this guard (see agents/solar_model.py)."
        )

    api_key = os.environ.get("UPSTAGE_API_KEY")
    if not api_key:
        raise RuntimeError("UPSTAGE_API_KEY is not set (check your .env file).")

    model_id = os.environ.get("SOLAR_MODEL_ID", "solar-pro4")
    base_url = os.environ.get("SOLAR_BASE_URL", "https://api.upstage.ai/v1")

    return OpenAIModel(
        client_args={"api_key": api_key, "base_url": base_url},
        model_id=model_id,
        params={"max_tokens": max_tokens},
    )
