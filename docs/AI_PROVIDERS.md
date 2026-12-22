# AI Provider Setup

Danny AI OS supports multiple providers through one manager with automatic fallback.

## Supported providers

| Provider | Environment key | API style |
| --- | --- | --- |
| OpenAI | `OPENAI_API_KEY` | OpenAI API |
| Google Gemini | `GEMINI_API_KEY` | OpenAI-compatible endpoint |
| DeepSeek | `DEEPSEEK_API_KEY` | OpenAI-compatible endpoint |
| Groq | `GROQ_API_KEY` | OpenAI-compatible endpoint |
| Anthropic Claude | `ANTHROPIC_API_KEY` | Anthropic Messages API |
| Perplexity | `PERPLEXITY_API_KEY` | OpenAI-compatible endpoint |
| Hugging Face | `HF_TOKEN` | Inference Providers router |

## Configure

1. Copy `.env.example` to `.env`.
2. Add the API keys you already have. You do not need every key.
3. Optionally change `AI_PROVIDER_ORDER` to control fallback order.
4. Optionally set `AI_DEFAULT_PROVIDER` to try one provider first.
5. Install dependencies with `pip install -r requirements.txt`.
6. Run `python app.py`.

The manager only attempts providers with a non-empty key. If a provider errors,
the next configured provider is tried. The status method reports whether a key
is present, never its value.

## Important

- This code does not create accounts, obtain API keys, or activate paid billing.
- Provider API usage may cost money even when a chat website has a free tier.
- Keep `.env` private. Never paste API keys into source code, issues, or commits.
- Provider/model availability and pricing can change; verify them with each provider.
