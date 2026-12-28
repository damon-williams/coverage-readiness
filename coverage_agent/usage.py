"""What a model call cost, from the token counts the API returns and the prices in config.toml."""


def tokens(usage) -> dict[str, int]:
    return {"input": usage.input_tokens, "cache_write": usage.cache_creation_input_tokens or 0,
            "cache_read": usage.cache_read_input_tokens or 0, "output": usage.output_tokens}


def dollars(counts: dict[str, int], prices: dict[str, float]) -> float:
    return sum(counts[kind] * prices[kind] for kind in counts) / 1_000_000
