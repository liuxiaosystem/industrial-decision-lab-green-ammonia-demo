# Capture the real Demo screenshot

The screenshot is intentionally captured from the running static Demo rather than generated or mocked.

From the private project root on Windows, run:

```cmd
python -m http.server 8088 -d "release\public_showcase\demo"
```

Open the Codex built-in browser with `Ctrl+Shift+B`, then visit:

```text
http://127.0.0.1:8088
```

Use a desktop viewport wide enough to show the scenario panel and results together. Save the screenshot exactly as:

```text
E:\AgentProject\吉林绿氨出口\release\public_showcase\docs\images\dashboard.png
```

After saving, return to the private project root and run the strict release audit:

```cmd
python scripts\public_release_audit.py --require-screenshot
```

Stop the local server with `Ctrl+C`.

