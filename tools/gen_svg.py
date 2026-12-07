"""Generate schematic UI illustrations for the README (not real screenshots)."""
import os, sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

W, H = 880, 500
ACC = "#e8590c"
FONT = "font-family='-apple-system,Segoe UI,Helvetica,Arial,sans-serif'"


def t(x, y, s, size=14, fill="#1f2328", weight="normal", anchor="start"):
    return (f"<text x='{x}' y='{y}' {FONT} font-size='{size}' fill='{fill}' "
            f"font-weight='{weight}' text-anchor='{anchor}'>{escape(s)}</text>")


def rect(x, y, w, h, fill="#fff", stroke="#d0d7de", r=8, sw=1, dash=None):
    d = f" stroke-dasharray='{dash}'" if dash else ""
    return (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' "
            f"stroke='{stroke}' stroke-width='{sw}'{d}/>")


def badge(x, y, n):
    return (f"<circle cx='{x}' cy='{y}' r='15' fill='{ACC}'/>" +
            t(x, y + 5, str(n), 15, "#fff", "bold", "middle"))


def highlight(x, y, w, h, n, bx=None, by=None):
    s = rect(x - 4, y - 4, w + 8, h + 8, "none", ACC, 10, 3)
    s += badge(bx if bx is not None else x - 4, by if by is not None else y - 4, n)
    return s


def side_hl(i, n, w=172):
    y = 82 + 32 * i - 20
    return rect(20, y, w, 28, "none", ACC, 8, 3) + badge(20 + w + 2, y + 14, n)


def frame(app, url, body, caption):
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         rect(0, 0, W, H, "#f6f8fa", "#d0d7de", 14),
         rect(1, 1, W - 2, 38, "#eaeef2", "none", 14),
         f"<circle cx='22' cy='20' r='6' fill='#ff5f57'/><circle cx='42' cy='20' r='6' fill='#febc2e'/><circle cx='62' cy='20' r='6' fill='#28c840'/>",
         rect(90, 9, 420, 22, "#fff", "#d0d7de", 11),
         t(104, 25, url, 12, "#57606a"),
         t(W - 16, 25, app + " (schematic)", 12, "#57606a", anchor="end")]
    s.append(body)
    s.append(rect(0, H - 44, W, 44, "#1f2328", "none", 0))
    s.append(t(W / 2, H - 16, caption, 15, "#fff", "bold", "middle"))
    s.append("</svg>")
    return "\n".join(s)


def sidebar(items, top_label=None):
    s = rect(12, 50, 200, H - 106, "#fff", "#d0d7de", 10)
    y = 82
    if top_label:
        s += t(28, y, top_label, 13, "#57606a", "bold"); y += 30
    for it in items:
        s += t(28, y, it, 14); y += 32
    return s


def chat_area(lines, input_text="Message...", x0=224, voice=None):
    s = rect(x0, 50, W - x0 - 12, H - 106, "#fff", "#d0d7de", 10)
    y = 90
    for who, txt in lines:
        if who == "me":
            w = min(9 * len(txt) + 30, 520)
            s += rect(W - 32 - w, y - 20, w, 32, "#ddf4ff", "#b6e3ff", 14)
            s += t(W - 32 - w + 15, y + 1, txt, 14)
        else:
            w = min(9 * len(txt) + 30, 520)
            s += rect(x0 + 20, y - 20, w, 32, "#f6f8fa", "#d0d7de", 14)
            s += t(x0 + 35, y + 1, txt, 14)
        y += 48
    s += rect(x0 + 20, H - 110, W - x0 - 52, 40, "#fff", "#8c959f", 20)
    s += t(x0 + 40, H - 84, input_text, 14, "#8c959f")
    if voice:
        cx, cy = W - 56, H - 90
        s += f"<circle cx='{cx}' cy='{cy}' r='16' fill='#1f2328'/>"
        for i, hh in enumerate([8, 14, 8]):
            s += f"<rect x='{cx - 8 + i * 6}' y='{cy - hh / 2}' width='3' height='{hh}' rx='1.5' fill='#fff'/>"
        s += rect(cx - 22, cy - 22, 44, 44, "none", ACC, 22, 3)
        s += badge(cx - 22, cy - 22, 2)
        s += t(cx - 30, cy - 30, voice, 13, ACC, "bold", "end")
    return s


def save(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)


DEMO = [("me", "переводи с вьетнамского на русский"),
        ("bot", "Вьетнамский на русский. Говорите."),
        ("me", "Cho tôi hai ly cà phê sữa đá."),
        ("bot", "Два кофе со льдом и молоком, пожалуйста."),
        ("me", "Сколько стоит?"),
        ("bot", "Bao nhiêu tiền?")]

# ---------- ChatGPT ----------
s = sidebar(["New chat", "Search chats", "Library", "Projects", "  + New project", "Chats..."])
s += chat_area([], "Ask anything")
s += side_hl(4, 1)
s += rect(330, 140, 420, 190, "#fff", "#8c959f", 12)
s += t(350, 172, "Create project", 17, weight="bold")
s += t(350, 204, "Project name", 13, "#57606a")
s += rect(350, 214, 380, 36, "#fff", "#8c959f", 8)
s += t(364, 238, "Translator")
s += rect(620, 276, 110, 36, ACC, "none", 18)
s += t(675, 299, "Create project", 13, "#fff", "bold", "middle")
s += highlight(350, 214, 380, 36, 2, 350, 214)
save("chatgpt-1-create.svg", frame("ChatGPT", "chatgpt.com", s,
     "1. Sidebar → New project → name it → Create project"))

s = sidebar(["New chat", "Projects", "  Translator", "Chats..."])
s += rect(224, 50, W - 236, H - 106, "#fff", "#d0d7de", 10)
s += t(250, 90, "Translator", 20, weight="bold")
s += t(W - 40, 90, "⋯", 22, anchor="end")
s += highlight(W - 60, 70, 26, 26, 1, W - 60, 70)
s += rect(560, 102, 280, 74, "#fff", "#8c959f", 8)
s += t(578, 128, "Project settings")
s += t(578, 158, "Delete project", 14, "#57606a")
s += highlight(566, 108, 200, 28, 2, 566, 108)
s += rect(250, 196, 590, 190, "#f6f8fa", "#8c959f", 10)
s += t(268, 224, "Instructions", 15, weight="bold")
s += t(268, 254, "# Role", 13, "#57606a")
s += t(268, 276, "You are a professional translator and linguist...", 13, "#57606a")
s += t(268, 298, "(paste the whole prompt.md here)", 13, ACC, "bold")
s += rect(740, 340, 84, 32, ACC, "none", 16)
s += t(782, 361, "Save", 13, "#fff", "bold", "middle")
s += highlight(250, 196, 590, 190, 3, 250, 196)
save("chatgpt-2-instructions.svg", frame("ChatGPT", "chatgpt.com/project", s,
     "2. ⋯ → Project settings → paste the prompt into Instructions → Save"))

s = sidebar(["New chat", "Projects", "  Translator", "    New chat in project"])
s += chat_area(DEMO, "New chat in Translator", voice="Voice")
s += side_hl(3, 1)
save("chatgpt-3-chat.svg", frame("ChatGPT", "chatgpt.com/project", s,
     "3. Start a chat inside the project and turn on voice mode"))

# ---------- Claude ----------
s = sidebar(["New chat", "Chats", "Projects", "Artifacts"])
s += rect(224, 50, W - 236, H - 106, "#fff", "#d0d7de", 10)
s += t(250, 92, "Projects", 20, weight="bold")
s += rect(W - 180, 70, 150, 34, ACC, "none", 17)
s += t(W - 105, 92, "+ New project", 13, "#fff", "bold", "middle")
s += side_hl(2, 1)
s += highlight(W - 180, 70, 150, 34, 2, W - 180, 70)
s += rect(300, 150, 460, 200, "#fff", "#8c959f", 12)
s += t(320, 182, "What are you working on?", 16, weight="bold")
s += rect(320, 196, 420, 34, "#fff", "#8c959f", 8)
s += t(334, 218, "Translator")
s += rect(320, 240, 420, 50, "#fff", "#d0d7de", 8)
s += t(334, 262, "Translates between any two languages", 13, "#57606a")
s += rect(620, 302, 120, 34, ACC, "none", 17)
s += t(680, 324, "Create project", 13, "#fff", "bold", "middle")
s += highlight(320, 196, 420, 34, 3, 320, 196)
save("claude-1-create.svg", frame("Claude", "claude.ai/projects", s,
     "1. Projects → + New project → name it → Create project"))

s = sidebar(["New chat", "Projects", "  Translator"])
s += rect(224, 50, 400, H - 106, "#fff", "#d0d7de", 10)
s += t(246, 90, "Translator", 20, weight="bold")
s += rect(246, 340, 360, 40, "#fff", "#8c959f", 20)
s += t(266, 366, "How can I help you today?", 14, "#8c959f")
s += rect(636, 50, W - 648, H - 106, "#f6f8fa", "#d0d7de", 10)
s += t(652, 82, "Instructions", 14, weight="bold")
s += t(652, 106, "Set project instructions", 13, ACC, "bold")
s += highlight(648, 90, 196, 24, 1, 648, 90)
s += t(652, 160, "Files", 14, weight="bold")
s += t(652, 184, "(not needed)", 13, "#57606a")
s += rect(300, 150, 420, 200, "#fff", "#8c959f", 12)
s += t(320, 180, "Set project instructions", 16, weight="bold")
s += rect(320, 192, 380, 100, "#f6f8fa", "#d0d7de", 8)
s += t(334, 216, "# Role", 13, "#57606a")
s += t(334, 238, "You are a professional translator...", 13, "#57606a")
s += t(334, 262, "(paste the whole prompt.md)", 13, ACC, "bold")
s += rect(570, 304, 130, 32, ACC, "none", 16)
s += t(635, 325, "Save instructions", 12, "#fff", "bold", "middle")
s += highlight(320, 192, 380, 100, 2, 320, 192)
save("claude-2-instructions.svg", frame("Claude", "claude.ai/project", s,
     "2. Set project instructions → paste the prompt → Save instructions"))

s = sidebar(["New chat", "Projects", "  Translator"])
s += chat_area(DEMO, "Reply...", voice="Voice mode")
s += side_hl(2, 1)
save("claude-3-chat.svg", frame("Claude", "claude.ai/project", s,
     "3. Open the project, start a chat there, turn on voice mode"))

# ---------- Gemini ----------
s = sidebar(["New chat", "Customize", "Recent..."])
s += rect(224, 50, W - 236, H - 106, "#fff", "#d0d7de", 10)
s += t(250, 90, "Customize", 20, weight="bold")
s += t(250, 128, "Skills", 15, ACC, "bold")
s += t(320, 128, "Other", 15, "#57606a")
s += side_hl(1, 1)
s += rect(242, 110, 60, 26, "none", ACC, 8, 3) + badge(300, 110, 2)
s += rect(W - 150, 70, 120, 34, ACC, "none", 17)
s += t(W - 90, 92, "Create", 13, "#fff", "bold", "middle")
s += rect(W - 154, 66, 128, 42, "none", ACC, 20, 3) + badge(W - 154, 66, 3)
s += rect(W - 250, 112, 220, 96, "#fff", "#8c959f", 8)
s += t(W - 236, 136, "Create with Gemini", 13, "#57606a")
s += t(W - 236, 162, "Create manually", 14, ACC, "bold")
s += t(W - 236, 188, "Upload", 13, "#57606a")
s += rect(W - 244, 146, 208, 24, "none", ACC, 6, 3) + badge(W - 30, 158, 4)
save("gemini-1-create.svg", frame("Gemini", "gemini.google.com", s,
     "1. Customize → Skills → Create → Create manually"))

s = rect(12, 50, W - 24, H - 106, "#fff", "#d0d7de", 10)
s += t(30, 84, "Name", 13, "#57606a")
s += rect(30, 94, 400, 34, "#fff", "#8c959f", 8)
s += t(44, 116, "translator")
s += highlight(30, 94, 400, 34, 1, 30, 94)
s += t(30, 160, "Instructions", 13, "#57606a")
s += rect(30, 170, W - 84, 190, "#f6f8fa", "#8c959f", 8)
s += t(44, 196, "# Role", 13, "#57606a")
s += t(44, 218, "You are a professional translator...", 13, "#57606a")
s += t(44, 242, "(paste the whole prompt.md)", 13, ACC, "bold")
s += highlight(30, 170, W - 84, 190, 2, 30, 170)
s += rect(W - 150, 64, 110, 34, ACC, "none", 17)
s += t(W - 95, 86, "Create", 13, "#fff", "bold", "middle")
s += highlight(W - 150, 64, 110, 34, 3, W - 150, 64)
save("gemini-2-instructions.svg", frame("Gemini", "gemini.google.com/skills", s,
     "2. Name it translator → paste the prompt → Create"))

s = sidebar(["New chat", "Customize", "Recent..."])
s += chat_area([], "/translator", voice="Live")
s += rect(244, H - 114, 140, 48, "none", ACC, 20, 3) + badge(244, H - 114, 1)
save("gemini-3-chat.svg", frame("Gemini", "gemini.google.com", s,
     "3. Type / and pick the skill, then try Live (voice is not documented)"))

# ---------- How it works ----------
s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='300' viewBox='0 0 {W} 300'>",
     rect(0, 0, W, 300, "#f6f8fa", "#d0d7de", 14),
     t(W / 2, 36, "Auto mode: the pair builds itself from the chat", 18, weight="bold", anchor="middle")]
boxes = [("You say in", "Russian", "→ asks: into which language?"),
         ("Partner says in", "Vietnamese", "→ Russian. Pair = ru ⇄ vi"),
         ("You say in", "Russian", "→ Vietnamese"),
         ("New partner says in", "Thai", "→ Russian. Pair = ru ⇄ th")]
x = 24
for i, (a, b, c) in enumerate(boxes):
    s.append(rect(x, 70, 194, 190, "#fff", "#d0d7de", 12))
    s.append(badge(x + 24, 98, i + 1))
    s.append(t(x + 97, 146, a, 13, "#57606a", anchor="middle"))
    s.append(t(x + 97, 176, b, 20, ACC, "bold", "middle"))
    s.append(t(x + 97, 222, c, 12, "#1f2328", anchor="middle"))
    if i < 3:
        s.append(t(x + 207, 170, "›", 30, "#8c959f", anchor="middle"))
    x += 212
s.append(t(W / 2, 288, "No commands needed. Any languages work, the example is just one pair.", 12, "#57606a", anchor="middle"))
s.append("</svg>")
save("auto-mode.svg", "\n".join(s))
print("ok")
