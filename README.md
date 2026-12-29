# Flatkey provider for Agent Zero

[Flatkey](https://flatkey.ai/?utm_source=agentzero&utm_medium=plugin&utm_campaign=own_agentzero) is an AI infrastructure platform with one API key for AI models and tools: images (Nano Banana 3, GPT Image 2.6), video (Seedance 2.5, Kling 4.0, Wan 3.0) and text (Gemini, DeepSeek, Qwen, Kimi, GLM).

This plugin adds its chat models to [Agent Zero](https://github.com/agent0ai/agent-zero), over an
OpenAI-compatible endpoint. For images and videos, use the same account with the [Flatkey MCP server](https://github.com/flatkey-ai/flatkey-mcp).

Flatkey maintains this plugin. It is not part of Agent Zero.

## Why a plugin?

Agent Zero can already reach Flatkey through "Other OpenAI compatible". This plugin adds **Flatkey** to the
provider dropdown, sets the base URL, loads your model list and keeps the key under its own name,
`FLATKEY_API_KEY`.

## Install

Install **Flatkey Provider** from the Plugin Hub in Agent Zero, or use **Install Plugin from Git** with
`https://github.com/flatkey-ai/agent-zero-flatkey`.

## Set up

1. Create a key: sign up or sign in at
   [console.flatkey.ai](https://console.flatkey.ai/sign-up?redirect=/keys&utm_source=agentzero&utm_medium=plugin&utm_campaign=own_agentzero),
   open **API Keys** and choose **Create API Key**. Keys start with `sk-`. Flatkey is prepaid, with no monthly
   plan.
2. In Agent Zero, open **Settings** → **Models** → **Edit Presets**.
3. Under **Main Model**, set **Provider** to **Flatkey**, paste the key into **API key**, type
   `deepseek-v4-1-flash-1214` as the model and save.
4. For Agent Zero's background tasks, set **Utility Model** the same way.

The embedding model can stay as it is. Agent Zero runs its default one itself, and Flatkey has no embedding models.

## Models

| Model | Maker |
|---|---|
| `deepseek-v4-1-flash-1214`, `deepseek-v4-pro` | DeepSeek |
| `qwen3.8-flash`, `qwen3.8-max`, `qwen4-max` | Qwen |
| `glm-5.3`, `glm-5.4` | GLM |
| `MiniMax-M4` | MiniMax |

- The model list loads from `https://router.flatkey.ai/v1/models` with your key. Until a key is saved, Agent Zero
  shows a generic list of OpenAI names instead.
- Your list also holds picture and video models, such as Seedream or Kling. They can't be used as a chat model.
- Prices of all models: `flatkey.ai/models`.

An agent sends its whole conversation with every step. To keep a run from spending more than you want, give the key
its own limit: under **API Keys**, open the three dots of the key, choose **Edit**, turn off **Unlimited Quota** and
enter an amount under **Quota (USD)**. A key that has used up its limit is refused.

## Where your data goes

- **Network:** Agent Zero sends your requests, with the prompts and files in them, to `https://router.flatkey.ai`
  with your Flatkey key. Flatkey passes them to the model service it uses for the model you picked. See the
  [privacy policy](https://flatkey.ai/privacy).
- **Code:** none. The plugin is one entry in `conf/model_providers.yaml`, with no tools and no dependencies.
- **Key:** Agent Zero stores it. The plugin holds no secrets.
- **Telemetry:** none.

## Check

With PyYAML installed, run `python tests/test_plugin_contract.py`.

## Remove

Remove **Flatkey Provider** in Agent Zero's plugin settings and pick another provider in the presets that used it.

## License

MIT
