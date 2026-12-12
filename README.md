# Felt Sharpener

**An offline Texas Hold'em tournament trainer.** Play full multi-table tournaments against 48 recurring
opponents, with a coach that explains every spot in plain English and an optional AI coach you can
ask anything.

Everything runs locally in your browser. It has no install step, no build and no internet
requirement. All graphics (low-poly PS2-style portraits, table, chips) and all audio (a jazz-lounge
soundtrack, card and chip sounds, character voices) are generated in code.

---

## Quick start

**Easiest: the single-file app.** Download `FeltSharpener` for your system (Windows, macOS or Linux)
from the [Releases](../../releases) page or the latest *Build executables* run under Actions, and
double-click it. It starts everything itself, AI-coach harness included, and opens the game in your
browser. Close its window to stop. See [`packaging/README.md`](packaging/README.md) for first-launch
warnings on macOS and Windows and for building it yourself.

**Option A: just play.** Double-click `index.html` (Chrome, Edge, Firefox or Safari).

**Option B: play with the AI coach harness (recommended if you use the AI coach).**

```sh
./start.sh            # macOS / Linux   (or: python3 server/harness.py)
start.bat             # Windows
```

This starts a tiny local server at <http://127.0.0.1:8765/> and opens the game. It needs Python 3
and nothing else.

Then: **Press Start → New Tournament → Shuffle Up & Deal.**

## Android (Pixel and other phones)

A ready-to-install APK lives at **`android/felt-sharpener.apk`**. It needs Android 8.0 or newer.

1. On your phone, open this repo on GitHub, go to `android/felt-sharpener.apk` and tap **Download** (the
   "View raw" link). Or copy the file to the phone over USB.
2. Open the downloaded file. Android asks you to allow installs from that app (Chrome or Files): tap
   **Settings → Allow from this source**, go back, and tap **Install**.
3. If Play Protect warns about an unknown app, tap **More details → Install anyway**. That warning
   appears for any app that isn't from the Play Store.

The app plays full-screen in landscape, works offline, and saves your progress on the phone. The
phone's **Back** button closes dialogs, opens the pause menu during a hand, and leaves the app from
the title screen.

**AI coach on the phone:** in Settings → AI Coach, use your computer's **LAN IP** instead of
`localhost` (e.g. `http://192.168.1.20:11434/v1`), with the phone on the same Wi-Fi. Ollama must listen
on the network (`OLLAMA_HOST=0.0.0.0`); in LM Studio, enable "Serve on local network". Hosted providers
(OpenAI, OpenRouter…) work from anywhere. The app sends these requests natively, so no CORS setup is
needed.

**Rebuilding the APK** (Ubuntu/Debian, no Android Studio needed):

```sh
sudo apt-get install aapt apksigner zipalign dalvik-exchange android-sdk-platform-23 default-jdk
android/build.sh
```

The script bundles `index.html`, `css/` and `js/` into the app unchanged, so any change to the game is
picked up on the next build.

**Signing key.** The APK is signed with a private key that is **not** in this repository (keys are
git-ignored). Supply it when building:

```sh
KEYSTORE=/path/to/felt-sharpener-key.keystore KS_PASS="$(cat /path/to/felt-sharpener-key.keystore.pass)" android/build.sh
# or copy them to android/release.keystore and android/release.keystore.pass, then just run android/build.sh
```

Keep the key and password private and backed up. Android only accepts an update signed with the same key
as the installed app. If you lose the key, you must uninstall (export your saved tournaments first) and
reinstall a build signed with a new one. Without a key, `build.sh` stops and prints how to create one.

## What's inside

| | |
|---|---|
| **Real tournament** | 9 / 18 / 27 / 45 players, 20,000-chip stacks, rising blinds with big-blind antes, background tables, table balancing and breaking, bubble, final table, payouts. Save and resume at any time. |
| **Full no-limit rules** | Min-raises, short all-ins that don't reopen betting, uncalled bets, side pots, split pots. Everything is verified by 3,000 fuzzed test hands. |
| **48 regulars** | Named characters with bios, hometowns, catchphrases and 3D portraits. Each plays one of nine real-world styles (Rock, Nit, Solid Regular, Loose-Aggressive, Maniac, Calling Station, Recreational, Shark, Trapper). Their records against you persist between tournaments. |
| **3-level coach** | **Big Picture** (stage, stack size, seat), **Table Read** (what's happened, who you're up against, what they likely hold), **Hand Coach** (hand strength, outs, win %, pot odds, recommended action and why). Toggle each level on or off as you improve. |
| **Decision grading** | Every decision you make is graded (good / OK / mistake / big mistake) with an explanation. Review any hand afterwards. |
| **AI coach** | Ask anything at any time. It sees the live table, your cards, the action, opponent profiles, the simulator's numbers and your recent hands. |
| **Learn section** | Rules, hand rankings, position, starting hands, pot odds and outs, post-flop play, tournament strategy, player types, and a chapter on **how a live tournament actually works** (declarations, string bets, protecting your cards, etiquette). |
| **Math Drills** | Quick-fire practice until the table math is automatic: **pot odds** (% needed to call), **count the outs** on real dealt draws (the out cards are revealed afterwards), **call or fold** (outs vs. price), **bet-size shortcuts** (½ pot → 25% …) and **estimate equity** (hand vs. hand or vs. a range, with an animated equity bar). Every answer gets a plain-English, step-by-step explanation; optional 15-second timer; 10 / 20 / endless sessions; accuracy, streaks and speed per drill type are tracked on *Your Progress*. Keyboard: `1`–`4` answer · `C`/`F` call/fold · `Enter` next. |
| **Glossary everywhere** | Every dotted word in the coach text shows a plain-English definition on hover or tap. |

**Keyboard:** `F` fold · `C` check/call · `R` bet/raise · `1`–`5` bet-size presets · `Space` next hand · `H` hide/show hints · `Esc` menu.

## Connecting the AI coach

Open **⚙ Settings → AI Coach** and fill in:

- **Endpoint URL:** any OpenAI-compatible `/v1` base URL, for example:
  - Ollama: `http://localhost:11434/v1`
  - LM Studio: `http://localhost:1234/v1`
  - llama.cpp server / vLLM: `http://localhost:8080/v1`
  - OpenAI: `https://api.openai.com/v1` · OpenRouter: `https://openrouter.ai/api/v1`
- **API key:** leave blank for local servers.
- **Model:** e.g. `llama3.1:8b`, `qwen2.5:14b`, `gpt-4o-mini`.

Click **Test connection**.

**How requests are routed**

- **Via the harness** (when you launched with `start.sh` / `harness.py`): the browser sends your
  question and the game state to `server/harness.py`. The harness wraps them in the coach prompt
  (`server/coach_prompt.md`, which begins *"You are a Texas Hold'em expert here to help the player
  understand…"*) and forwards the request to your endpoint. No CORS setup is needed.
- **Direct** (when you opened `index.html` as a file): the browser calls your endpoint itself with the
  same prompt. The endpoint must allow browser (CORS) requests. For Ollama, start it with
  `OLLAMA_ORIGINS=*`. For LM Studio, enable CORS in the server settings.

The harness can also take defaults from environment variables. They are used when the in-game fields
are blank:

```sh
FELT_LLM_ENDPOINT=http://localhost:11434/v1 FELT_LLM_MODEL=llama3.1:8b python3 server/harness.py
```

To change the coach's personality or instructions, edit `server/coach_prompt.md`, then run
`node tools/sync-prompt.js` so direct mode uses the same text.

Without an AI endpoint, the chat still answers from the built-in coach.

## Project layout

```
index.html              the app (open this)
css/main.css            PS2-era styling
js/core/                pure game logic (also runs under Node for tests)
  cards.js              deck, 7-card evaluator, Monte Carlo equity, outs
  preflop.js            169-hand strength ranking, ranges, push/fold charts
  engine.js             no-limit hand engine (blinds, antes, betting, side pots)
  strategy.js           shared "brain": range estimation + recommendations
  ai.js                 personality-driven opponents
  roster.js             the 48 characters and 9 playing styles
  tournament.js         multi-table tournament manager
js/game/                browser UI: table view, controller, coach text, audio, avatars, screens, lessons
server/harness.py       local server + AI-coach proxy (Python standard library only)
android/                Android app shell (WebView + native HTTP bridge), build script, APK
server/coach_prompt.md  the coach's system prompt
packaging/              single-file executable build (PyInstaller spec, build scripts, smoke test)
tests/                  unit, integration and browser end-to-end tests
tools/                  dev helpers (preflop table generator, prompt sync, bot simulator)
```

## Tests

```sh
npm test               # engine, evaluator, strategy, tournaments, coach, harness (Node 18+, Python 3)
npm run test:e2e       # browser end-to-end tests (needs Playwright + Chromium)
```

Your progress (settings, stats, opponent records, hand histories, any tournament in progress) is
stored in your browser's localStorage.
