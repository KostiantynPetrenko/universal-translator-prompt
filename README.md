# Universal Translator Prompt

A single prompt that turns ChatGPT, Claude, Gemini or any other AI chat into a quiet, accurate translator for **any pair of languages**.

You paste it once into a project (or a Gemini skill), open a chat there, switch on voice mode and talk. The assistant speaks the translation aloud and nothing else.

> **Voice only.** This translator is made for voice mode in the mobile app: you speak, the other person speaks, the phone says the translation out loud. Use it as a live interpreter in a shop, a taxi or a hotel. Typed chat technically works too, but it is not how the prompt is meant to be used and the guides below assume voice.

![Auto mode](images/auto-mode.svg)

## What it does

- **Any languages, both ways.** Nothing is hard-coded. Works for Vietnamese ⇄ Russian, Spanish ⇄ Japanese, Arabic ⇄ German and every other pair.
- **No setup commands needed.** The assistant works out your language and your partner's language from the chat and translates in both directions automatically.
- **Optional commands in any language.** `Vietnamese to Russian`, `переводи с вьетнамского на русский`, `de ↔ en`, `to Japanese`, `auto`. A command gets one short spoken confirmation, never a stray word like "Translating".
- **Built for speech.** Replies are written for the ear: no symbols, lists or comments, just the translated sentence. Recognition slips are fixed from context.
- **Command plus text in one message.** `to French: Where is the station?` sets the language and translates right away.
- **Numbers done right.** Number words never stay in the source language. Spoken phrases get number words; prices, dates and phone numbers keep digits in the target format.
- **Clean output.** Only the translation. Formatting, emoji, links and code are preserved.
- **Natural style.** Same tone and politeness level as the original, everyday phrases sound native.

## Quick start

1. Copy the whole text of [`prompt.md`](prompt.md) (open it, click **Raw**, select all, copy).
2. Create a project in your AI app and paste the prompt into its **instructions** field. Step-by-step guides with pictures are below.
3. On your phone, open a new chat **inside that project**, switch on **voice mode** and start talking. See [Voice mode](#voice-mode) for what to check in each app.

| App | Where the prompt goes | Guide |
|---|---|---|
| ChatGPT | Project → Project settings → Instructions | [ChatGPT](#chatgpt) |
| Claude | Project → Set project instructions | [Claude](#claude) |
| Gemini | Customize → Skills → Create manually | [Gemini](#gemini) |
| Anything else | Custom instructions / bot / space, or the first message | [Other assistants](#other-assistants) |

> The pictures below are simplified schematics. Menu names and positions change from time to time, so the real screens may look a little different.

---

## ChatGPT

Uses **Projects**. Instructions saved in a project apply to every chat inside it.

**1. Create a project.** On the web, hover over **Projects** in the sidebar and click **+** (New project). In the phone app, tap **+**. Type a name such as `Translator` and click **Create project**.

![ChatGPT step 1](images/chatgpt-1-create.svg)

**2. Add the prompt.** Open the project, click the **⋯** menu in the top right corner, choose **Project settings**, paste the prompt into the **Instructions** field, click **Save**. Project instructions apply only inside that project.

![ChatGPT step 2](images/chatgpt-2-instructions.svg)

**3. Use it by voice.** In the ChatGPT phone app open your projects (on iPhone and Android they are under **Explore**, the four-circle icon), open `Translator`, start a new chat there and tap the **Voice** icon in the message bar. OpenAI lists voice among the tools that work inside projects.

![ChatGPT step 3](images/chatgpt-3-chat.svg)

**Good to know about ChatGPT voice:**
- The current voice mode is called **Live**. OpenAI retires the older Advanced and Standard voices on December 11, 2026.
- OpenAI says Live is built mainly for one-on-one talk and is not yet optimized for several speakers: it may react when two people talk to each other. Speak in turns, and use the mute button on the voice screen while the other person is not speaking to the phone.
- If Live misreads your language, set it under **Settings → Voice → Language**.
- Say one test phrase first. If ChatGPT answers instead of translating, the chat was started outside the project.

**No Projects in your plan?** Create a custom GPT instead (Explore GPTs → Create → Configure → Instructions) and paste the prompt there. Or use the [first-message method](#other-assistants).

---

## Claude

Uses **Projects**. Project instructions apply to every chat inside the project.

**1. Create a project.** Click **Projects** in the left sidebar (or go to `claude.ai/projects`), click **+ New project**, type a name such as `Translator`, click **Create project**.

![Claude step 1](images/claude-1-create.svg)

**2. Add the prompt.** On the project page click **Set project instructions**, paste the prompt, click **Save instructions**. You do not need to upload any files.

![Claude step 2](images/claude-2-instructions.svg)

**3. Use it by voice.** In the Claude phone app go to Projects, pick `Translator`, start a chat and tap the voice mode button (the sound-wave icon next to the microphone).

![Claude step 3](images/claude-3-chat.svg)

Voice mode in Claude works in project chats, and the project instructions stay active. Hands-free is the default. In a noisy shop switch to push-to-talk in the voice settings.

**Tip:** do not paste the prompt into Settings → personal instructions. That would turn every chat into a translator, not only this project.

---

## Gemini

> **Voice in Gemini is not supported for this translator.** Google is replacing Gems with **skills** (for personal accounts from November 17, 2026, existing Gems are migrated automatically). Google's help center says Gems can't be used with Gemini Live, and the skills documentation does not mention Live at all. Use **Claude** or **ChatGPT** if you need voice. The steps below set up the translator as a Gemini skill for typed use and for your own test of Live.

**1. Create a skill.** Go to `gemini.google.com`, click **Customize** in the sidebar (under **More** if you don't see it), open **Skills**, click **Create**, choose **Create manually**.

![Gemini step 1](images/gemini-1-create.svg)

**2. Add the prompt.** Name the skill `translator` (lowercase, hyphens only if you need a space), paste the prompt as its instructions and click **Create**.

![Gemini step 2](images/gemini-2-instructions.svg)

**3. Use it.** In a new chat type **/** and pick `translator`, then send text. You can switch the same chat to **Live**, but Google does not document whether a skill stays active in Live, so test one phrase before relying on it.

![Gemini step 3](images/gemini-3-chat.svg)

---

## Other assistants

The prompt is plain text and works with any capable chat model.

- **App has projects, custom bots, spaces or agents with an instructions field:** create one and paste the prompt into that field. This is the best option because the rules apply to every new chat.
- **App has only global custom instructions:** you can paste it there, but then every chat becomes a translator.
- **App has nothing like that:** start a new chat and send the prompt as the first message (typed), then switch to voice in that same chat. Then send text as usual. Repeat in each new chat. In very long chats the model may start to forget the rules; open a fresh chat if that happens.

---

## Voice mode

| App | How to start voice in the project | What to check |
|---|---|---|
| Claude | Project chat → sound-wave icon | Works in project chats. Push-to-talk helps in noisy places. |
| ChatGPT | Project chat → Voice icon | Live is tuned for one speaker. Speak in turns, mute between turns. |
| Gemini | Not supported for voice | Gems don't work in Live, skills in Live are undocumented. Use Claude or ChatGPT. |

Tips for live conversations:
- Hold the phone between you and the other person. Each of you speaks in turn and waits for the translation.
- Speak in full, short sentences. Pause after each one.
- If the app has a voice language setting, set it to your own language. The prompt corrects small recognition mistakes from context.
- Commands work by voice too: say "Vietnamese to Russian" or "auto".

## How to use it

### Just talk (auto mode)

You do not have to name any language.

1. Say something in your own language. If the assistant does not know yet which language to translate into, it asks once.
2. Let the other person speak. It is translated into your language, and that language becomes the partner language.
3. From now on everything works both ways: your language goes into the partner's, the partner's into yours.
4. A message in a new foreign language switches the partner language.

### Commands (optional)

Write them in any language, with full names or codes.

| You say | What happens |
|---|---|
| `Vietnamese to Russian` | Vietnamese → Russian. Text already in Russian goes into Vietnamese. |
| `переводи с вьетнамского на русский` | Same thing, written in Russian. Reply: `Вьетнамский на русский. Говорите.` |
| `English and Japanese` / `en ja` | Both ways. |
| `to Spanish` | Everything into Spanish. Text already in Spanish goes into your language. |
| `to French: Where is the station?` | Sets French and translates the sentence immediately. |
| `just this one in German: ...` | One-time translation, the active pair stays. |
| `auto` / `reset` | Back to auto mode. |

### Example

```
You:        переводи с вьетнамского на русский
Assistant:  Вьетнамский на русский. Говорите.
You:        Cho tôi hai ly cà phê sữa đá.
Assistant:  Два кофе со льдом и молоком, пожалуйста.
You:        Сколько стоит?
Assistant:  Bao nhiêu tiền?
```

### Tips

- Keep one project for translation only. Do not mix it with other tasks.
- For a long trip or a long conversation, keep one chat open: the pair is remembered inside the chat.
- Check the internet connection before you rely on it: voice mode needs a stable connection.
- If a translation looks off, send `auto` and the text again, or start a new chat in the project.
- The assistant never explains its translation. If you want an explanation, ask in a normal chat outside the project.

## Troubleshooting

| Problem | Fix |
|---|---|
| Answers "Translating", "OK" or similar instead of a confirmation | Make sure the latest `prompt.md` is in the instructions, not an older version. |
| Asks which language to use | It could not tell your language or the target. Answer once, or send a command like `to Thai`. |
| Translates into the wrong direction | Send a command with a direction, e.g. `Thai to English`. |
| Ignores the rules completely | The chat or the voice session started outside the project / skill. Open a new chat inside it, then start voice there. |
| Talks back instead of translating | Same cause, or an old prompt. Update the instructions and restart voice inside the project. |

## Changelog

- **v2.1** (December 2026)
  - The translator is now voice-first: replies are made for speech, confirmations are spoken in words, recognition errors are fixed from context.
  - Guides explain how to start voice mode inside the project in each app and what to check.
  - Gemini guide moved from Gems to skills. Voice in Gemini is marked as not supported.
- **v2** (December 2026)
  - Fixed: a language command such as "translate from Vietnamese to Russian" got a bare "Translating" reply. Now the reply is one confirmation line with the pair, and a command followed by text is translated at once.
  - New: full auto mode. The assistant detects both languages from the chat without any command.
  - New: a direction also works backwards, so text is never returned in the same language.
  - The prompt is language-neutral and works for users of any language.
- **v1** First public version.

## License

[MIT](LICENSE). Use it, change it, share it.
