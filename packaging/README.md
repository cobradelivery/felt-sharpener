# Single-file executable

`FeltSharpener` (`FeltSharpener.exe` on Windows) is the whole app in one file: the game, the AI-coach
harness and a private copy of Python. Double-click it and it starts the local server and opens the game
in your browser. Nothing else needs installing: no Python, no venv, no services.

The window that opens shows the address (<http://127.0.0.1:8765/>). Close it to stop the game. If you
double-click again while it's running, it just opens the running copy. Saved progress lives in the
browser for that address, so it carries over from `start.sh` / `start.bat` too.

The AI coach stays optional and works exactly as before: set it in **Settings → AI Coach**, or launch
with `FELT_LLM_ENDPOINT`, `FELT_LLM_API_KEY` and `FELT_LLM_MODEL` set. `--port`, `--host` and
`--no-browser` also work as before.

## Getting a build

**From GitHub Actions.** The *Build executables* workflow builds Windows (x64), macOS (Apple Silicon)
and Linux (x64) on every push to `main` and every pull request, smoke-tests each one, and uploads them
as artifacts on the run's page. Push a tag such as `v2.1.0` and the three files are also attached to a
release for that tag. You can start it by hand from the Actions tab (*Run workflow*).

**Locally.** You need Python 3.9+ once, to build. The script makes a throwaway `.build-venv` with
PyInstaller; the result does not depend on it.

```sh
packaging/build.sh        # macOS / Linux  → dist/FeltSharpener
packaging\build.bat       # Windows        → dist\FeltSharpener.exe
python3 packaging/smoke_test.py dist/FeltSharpener   # optional check
```

PyInstaller doesn't cross-compile, so each OS's build has to be made on that OS (which is what the
workflow does).

## First launch on macOS and Windows

The builds aren't code-signed, so the OS warns the first time:

- **macOS:** double-clicking shows "can't be opened". Open **System Settings → Privacy & Security**,
  scroll down and click **Open Anyway** next to FeltSharpener. Or run
  `xattr -d com.apple.quarantine FeltSharpener` once. It opens in Terminal, which is the window to close
  when you're done.
- **Windows:** SmartScreen says "Windows protected your PC". Click **More info → Run anyway**.

Builds made on your own machine skip these warnings.

## How it works

`packaging/felt-sharpener.spec` packs `server/harness.py` with `index.html`, `css/`, `js/` and
`server/coach_prompt.md` into one file. At start-up the files unpack to a temporary folder and the
harness serves them from there (`harness.py` checks `sys.frozen`). Edit the game as usual and rebuild;
the spec picks the files up from the repo.
