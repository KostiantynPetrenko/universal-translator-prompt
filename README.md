# Universal Translator Prompt

A single prompt that turns ChatGPT, Claude, Gemini or any other AI chat into a quiet, accurate translator for **any pair of languages**.

You paste it once into a project (or a Gem), then just send text. The assistant answers with the translation and nothing else.

![Auto mode](images/auto-mode.svg)

## What it does

- **Any languages, both ways.** Nothing is hard-coded. Works for Vietnamese ⇄ Russian, Spanish ⇄ Japanese, Arabic ⇄ German and every other pair.
- **No setup commands needed.** The assistant works out your language and your partner's language from the chat and translates in both directions automatically.
- **Optional commands in any language.** `Vietnamese to Russian`, `переводи с вьетнамского на русский`, `de ↔ en`, `to Japanese`, `auto`. A command gets a one-line confirmation, never a stray word like "Translating".
- **Command plus text in one message.** `to French: Where is the station?` sets the language and translates right away.
- **Numbers done right.** Number words never stay in the source language. Spoken phrases get number words; prices, dates and phone numbers keep digits in the target format.
- **Clean output.** Only the translation. Formatting, emoji, links and code are preserved.
- **Natural style.** Same tone and politeness level as the original, everyday phrases sound native.

## Quick start

1. Copy the whole text of [`prompt.md`](prompt.md) (open it, click **Raw**, select all, copy).
2. Create a project in your AI app and paste the prompt into its **instructions** field. Step-by-step guides with pictures are below.
3. Open a new chat **inside that project** and send text.

| App | Where the prompt goes | Guide |
|---|---|---|
| ChatGPT | Project → Project settings → Instructions | [ChatGPT](#chatgpt) |
| Claude | Project → Set project instructions | [Claude](#claude) |
| Gemini | Gem → Instructions | [Gemini](#gemini) |
| Anything else | Custom instructions / bot / space, or the first message | [Other assistants](#other-assistants) |

> The pictures below are simplified schematics. Menu names and positions change from time to time, so the real screens may look a little different.

---

## ChatGPT

Uses **Projects**. Instructions saved in a project apply to every chat inside it.

**1. Create a project.** In the left sidebar click **New project**, type a name such as `Translator`, click **Create project**.

![ChatGPT step 1](images/chatgpt-1-create.svg)

**2. Add the prompt.** Open the project, click the **⋯** menu in the top right corner, choose **Project settings**, paste the prompt into **Instructions**, click **Save**.

![ChatGPT step 2](images/chatgpt-2-instructions.svg)

**3. Use it.** Start a new chat from the project page (not from the general "New chat" button) and send text.

![ChatGPT step 3](images/chatgpt-3-chat.svg)

**On your phone:** projects created on the web show up in the ChatGPT mobile app. Open the project there and start a chat inside it.

**No Projects in your plan?** Create a custom GPT instead (Explore GPTs → Create → Configure → Instructions) and paste the prompt there. Or use the [first-message method](#other-assistants).

---

## Claude

Uses **Projects**. Project instructions apply to every chat inside the project.

**1. Create a project.** Click **Projects** in the left sidebar (or go to `claude.ai/projects`), click **+ New project**, type a name such as `Translator`, click **Create project**.

![Claude step 1](images/claude-1-create.svg)

**2. Add the prompt.** On the project page click **Set project instructions**, paste the prompt, click **Save instructions**. You do not need to upload any files.

![Claude step 2](images/claude-2-instructions.svg)

**3. Use it.** Start a chat from the project page and send text.

![Claude step 3](images/claude-3-chat.svg)

**On your phone:** open the Claude app, go to Projects, pick `Translator`, start a chat.

**Tip:** do not paste the prompt into Settings → personal instructions. That would turn every chat into a translator, not only this project.

---

## Gemini

Uses **Gems** (custom versions of Gemini with saved instructions). Gems are created on the web and then work in the mobile app too.

**1. Create a Gem.** Go to `gemini.google.com`, click **Explore Gems** in the left sidebar (older layouts call it **Gem manager**), then **New Gem**.

![Gemini step 1](images/gemini-1-create.svg)

**2. Add the prompt.** Type a name such as `Translator`, paste the prompt into **Instructions**. You can test it in the preview on the right. Click **Save**. Do not use the "rewrite instructions" helper, it can change the rules.

![Gemini step 2](images/gemini-2-instructions.svg)

**3. Use it.** Open the Gem from the sidebar (or from the Gems list in the mobile app) and send text.

![Gemini step 3](images/gemini-3-chat.svg)

---

## Other assistants

The prompt is plain text and works with any capable chat model.

- **App has projects, custom bots, spaces or agents with an instructions field:** create one and paste the prompt into that field. This is the best option because the rules apply to every new chat.
- **App has only global custom instructions:** you can paste it there, but then every chat becomes a translator.
- **App has nothing like that:** start a new chat and send the prompt as the first message. Then send text as usual. Repeat in each new chat. In very long chats the model may start to forget the rules; open a fresh chat if that happens.

---

## How to use it

### Just send text (auto mode)

You do not have to name any language.

1. Write something in your own language. If the assistant does not know yet which language to translate into, it asks once.
2. Paste or type the other person's message. It is translated into your language, and that language becomes the partner language.
3. From now on everything works both ways: your language goes into the partner's, the partner's into yours.
4. A message in a new foreign language switches the partner language.

### Commands (optional)

Write them in any language, with full names or codes.

| You send | What happens |
|---|---|
| `Vietnamese to Russian` | Vietnamese → Russian. Text already in Russian goes into Vietnamese. |
| `переводи с вьетнамского на русский` | Same thing, written in Russian. Reply: `Вьетнамский → русский. Присылайте текст.` |
| `English and Japanese` / `en ja` | Both ways. |
| `to Spanish` | Everything into Spanish. Text already in Spanish goes into your language. |
| `to French: Where is the station?` | Sets French and translates the sentence immediately. |
| `just this one in German: ...` | One-time translation, the active pair stays. |
| `auto` / `reset` | Back to auto mode. |

### Example

```
You:        переводи с вьетнамского на русский
Assistant:  Вьетнамский → русский. Присылайте текст.
You:        Cho tôi hai ly cà phê sữa đá.
Assistant:  Два кофе со льдом и молоком, пожалуйста.
You:        Сколько стоит?
Assistant:  Bao nhiêu tiền?
```

### Tips

- Keep one project for translation only. Do not mix it with other tasks.
- For a long trip or a long conversation, keep one chat open: the pair is remembered inside the chat.
- If a translation looks off, send `auto` and the text again, or start a new chat in the project.
- The assistant never explains its translation. If you want an explanation, ask in a normal chat outside the project.

## Troubleshooting

| Problem | Fix |
|---|---|
| Answers "Translating", "OK" or similar instead of a confirmation | Make sure the latest `prompt.md` is in the instructions, not an older version. |
| Asks which language to use | It could not tell your language or the target. Answer once, or send a command like `to Thai`. |
| Translates into the wrong direction | Send a command with a direction, e.g. `Thai to English`. |
| Ignores the rules completely | The chat was probably started outside the project / Gem. Open a new chat inside it. |

## Changelog

- **v2** (December 2026)
  - Fixed: a language command such as "translate from Vietnamese to Russian" got a bare "Translating" reply. Now the reply is one confirmation line with the pair, and a command followed by text is translated at once.
  - New: full auto mode. The assistant detects both languages from the chat without any command.
  - New: a direction also works backwards, so text is never returned in the same language.
  - The prompt is language-neutral and works for users of any language.
- **v1** First public version.

## License

[MIT](LICENSE). Use it, change it, share it.
