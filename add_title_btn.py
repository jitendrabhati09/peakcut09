from pathlib import Path
import shutil

path = Path(r"C:\Users\admin\peakcut\web\index.html")
backup = path.with_suffix(".html.bak")
if not backup.exists():
    shutil.copy2(path, backup)

text = path.read_text(encoding="utf-8")

# 1. Add the "Video title (on video)" input and "Update video" button
old_ui = '<div class="ce3-f"><label>Title <small id="cdsaved"></small><button type="button" class="btn sm ghost ce3-ai" data-act="writetext">${ic("bolt")}Write again with AI</button></label><input data-tx="title" maxlength="100" value="${esc(c.title)}" placeholder="What the post is called"></div>'
new_ui = (
    '${["done", "error"].includes(c.status) ? `<div class="ce3-f"><label>Video title (on video)</label>'
    '<div class="row" style="flex-wrap:nowrap"><input id="cd_hook" maxlength="60" value="${esc(c.hook || "")}" placeholder="Text burned into the video">'
    '<button type="button" class="btn sm primary" data-act="cdhook">${ic("scissors")}Update video</button></div></div>` : ""}\n          '
    + old_ui
)

# 2. Add the click handler that re-renders the clip with the new video title
old_js = 'if (a === "cdremake") { const v = $("#cd_tpl")?.value; if (!v) return;'
new_js = (
    'if (a === "cdhook") { const hook = $("#cd_hook")?.value.trim() ?? ""; '
    'await send(`/api/jobs/${D.jid}/clips/${D.cid}/render`, {hook}); '
    'toast("Updating video with new title...", "ok"); await tick(); return drawClipDlg(true); }\n      '
    + old_js
)

if 'data-act="cdhook"' in text:
    print("Already patched! Refresh your browser.")
elif old_ui not in text or old_js not in text:
    print("ERROR: Could not find the exact lines to patch in index.html.")
else:
    text = text.replace(old_ui, new_ui, 1).replace(old_js, new_js, 1)
    path.write_text(text, encoding="utf-8")
    print("SUCCESS: Title edit button added! Press Ctrl+F5 in your browser.")