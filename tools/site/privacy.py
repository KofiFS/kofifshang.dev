"""/clutch/privacy: the privacy policy for Clutch (Microsoft Store listing: Clutch Clips).

Keep this in step with what the app actually does. Facts checked against the Clutch repo on
2026-11-19: no analytics or crash reporting; the official cloud server address is empty in shipped
builds; AI features call Anthropic with the user's own key; voice transcription runs on the PC.
"""
from parts import *
from pages import phero
from cases import block

UPDATED = "November 19, 2026"

def clutch_privacy():
    sections = [
        ("01", "Short version", "Your clips are yours.", '''
      <p>Clutch records your games on your PC and keeps everything there. There’s no Clutch account to make, no analytics and no tracking. Clutch never sees, keeps, sells or uses your videos. Something leaves your PC only when you send it somewhere yourself.</p>'''),
        ("02", "On your PC", "What Clutch keeps, and where.", '''
      <ul class="ticks" style="display:grid;gap:.625rem">
        <li><strong>Clips and recordings</strong> go to the folder you choose (by default <code>Videos\\Clutch</code>).</li>
        <li><strong>Settings, the clip list and logs</strong> stay in Clutch’s own app-data folder.</li>
        <li><strong>Secrets you enter</strong>, like a Discord webhook, an Anthropic API key or YouTube sign-in, are encrypted with Windows’ own data protection (DPAPI). Only your Windows account can read them.</li>
        <li>Uninstalling Clutch removes its app data. Your clips stay in your clips folder until you delete them.</li>
      </ul>'''),
        ("03", "Leaving your PC", "Only when you turn something on.", '''
      <p>Each of these is off until you set it up. Each one sends data straight from your PC to the service you picked, and that service’s own privacy policy applies:</p>
      <ul class="ticks" style="display:grid;gap:.625rem">
        <li><strong>Your cloud.</strong> Clutch copies clips into the folder of a cloud app you already use (Google Drive, OneDrive, Dropbox or iCloud), and that app uploads them to your account. Clutch never sees your cloud login.</li>
        <li><strong>YouTube upload.</strong> You sign in with Google, and clips you choose upload to your channel.</li>
        <li><strong>Discord.</strong> Clips you share are posted to the Discord webhook you entered.</li>
        <li><strong>AI features</strong> (auto-titles, the smart clip check and settings import). Video frames or screenshots are sent to Anthropic using <em>your own</em> API key. Without a key, these features stay off.</li>
        <li><strong>Voice commands and captions</strong> run on your PC. The first time you use them, Clutch downloads the speech model from Hugging Face. Your audio never leaves your PC.</li>
        <li><strong>Updates.</strong> The Microsoft Store version is updated by the Store. The installer version checks GitHub for new releases.</li>
      </ul>'''),
        ("04", "Clutch Cloud", "Optional, and not switched on yet.", '''
      <p>Clutch has an optional cloud for share links and backup. It isn’t switched on in current versions. If you sign in once it is, it stores:</p>
      <ul class="ticks" style="display:grid;gap:.625rem">
        <li>The name, picture and email from the account you sign in with (Discord, Google or Twitch).</li>
        <li>The clips you choose to upload, and their titles. Share links can expire.</li>
        <li>Your plan. If you pay for Pro, payments go through Stripe and Clutch never sees your card.</li>
      </ul>
      <p>Uploaded clips are used only to show them to people you share them with. Nothing is used for advertising or AI training. You can delete any uploaded clip from the app at any time.</p>'''),
        ("05", "Sponsored cards", "Off unless you turn them on.", '''
      <p>Clutch can show one small sponsored card on its Home and Clips pages, never in a game. It’s off by default. The cards are built into the app and don’t track you.</p>'''),
        ("06", "Children", "Not directed at children under 13.", '''
      <p>Clutch is a general-audience tool and doesn’t knowingly collect personal information from children. Since Clutch collects nothing unless you turn on a cloud feature, a child using Clutch on its own shares nothing with us.</p>'''),
        ("07", "Contact", "Questions or a deletion request.", f'''
      <p>To ask about this policy, or to have Clutch Cloud data deleted, use the <a href="/start">contact form</a>. If this policy changes, the date below changes too, and important changes will be announced in the app.</p>
      <p class="muted">Last updated {UPDATED}.</p>'''),
    ]
    body = "".join(block(n, label, title, f'<div class="cs-prose">{inner}</div>', f"p{n}") for n, label, title, inner in sections)
    return head("Clutch privacy policy — Kofi Shang",
                "How Clutch (Clutch Clips on the Microsoft Store) handles your data: your clips stay on your PC unless you choose to share them.",
                "/clutch/privacy") + nav() + f'''
<main id="main">
{phero("Clutch · Privacy", "Clutch <em>privacy</em> policy", f"Clutch (listed as Clutch Clips in the Microsoft Store) is made by Shangko Co. Last updated {UPDATED}.")}
{body}
</main>
''' + foot()
