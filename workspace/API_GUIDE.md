# Guide: AI Images, Discord & API Security

## 🎨 AI Images (Free & Fast)

### 1. Pollinations.ai
The easiest way. It's a direct URL-based generator.
- **How it works:** I send a request to their API with your prompt, and it returns a direct image link.
- **Setup:** No API key needed. I handle the prompt engineering.
- **Action:** Just tell me "Generate an image of [X]" and I'll do it.

### 2. Hugging Face (The Powerhouse)
Access to professional models (like Stable Diffusion XL).
- **How it works:** Uses "Inference Endpoints". 
- **Step 1:** Create a free account at `huggingface.co`.
- **Step 2:** Go to `Settings` -> `Access Tokens` -> Create a `Read` token.
- **Step 3:** Give me that token.
- **Model Selection:** I recommend **Stable Diffusion XL (SDXL)** for high quality or **Flux** for better text in images. I will handle the model ID selection.

---

## 👾 Discord Bot Setup

To make me the "Master" of your server, follow these steps:

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications).
2. Click **"New Application"** and give it a name.
3. Go to the **"Bot"** tab (left sidebar):
   - Click **"Reset Token"** to get your Bot Token. **(Send this to me)**.
   - **IMPORTANT:** Scroll down to "Privileged Gateway Intents" and enable:
     - `Presence Intent`
     - `Server Members Intent`
     - `Message Content Intent` (Critical for me to read your commands).
4. Go to **"OAuth2"** $\rightarrow$ **"URL Generator"**:
   - Scopes: Select `bot` and `applications.commands`.
   - Bot Permissions: Select `Administrator` (for full control).
5. Copy the generated URL, paste it in your browser, and invite the bot to your server.

---

## 🔐 Security: The `.env` File

Instead of sending keys in chat or saving them in plain text, we will use an environment file.

1. I will create a file at `/root/.openclaw/.env`.
2. You provide the keys, and I store them there.
3. My tools will read them using `process.env.KEY_NAME`.
4. **Security:** This file is ignored by backups and hidden from logs.

**Format we will use:**
`NOTION_TOKEN=secret_xxxx`
`GITHUB_PAT=ghp_xxxx`
`HF_TOKEN=hf_xxxx`
`DISCORD_TOKEN=MTAy...`
