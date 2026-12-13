# Mission: Mobile Praman app, round 2: try to break it (logged in with the demo account)
First read AGENT_BRIEF.md for how to drive the browser, take numbered screenshots and write report.md + findings.json. The rules below OVERRIDE anything in AGENT_BRIEF.md, its budget of 30 actions included.

The app: https://app.mobilepraman.com, the web app of Mobile Praman, an Indian software for second-hand mobile phone shops (purchases, lot purchases, sales and bills, stock, repairs, seller checks, IMEI checks). It is the real, live system. You work inside the company's demo shop "Mobile Praman Demo" (trial plan, 0 credits). The company asked for this round: use every screen the way a careless or confused user would, and find what breaks before their customers do.

Login: read briefs/app-login.txt with the Read tool. On the login screen, type the mobile number, press the button that asks for the OTP ("Send OTP", "Get OTP" or "Continue"), then type the fixed code where the OTP is asked. That login button is the one exception to the send rule below. Never write the number or the code in report.md, findings.json, file names or anywhere else: write "the demo account". Every screenshot of the login screens, and of any screen that shows the demo account's mobile number (profile, header, settings), gets "login" in its name (`python3 scripts/web/screen.py results/<persona> 02-login`). Never list those screenshots in report.md or findings.json.

Two other testers use the same demo account at the same time, on other devices. If the app logs you out by itself, that is the "same login in two places" check the company asked for: write down the time and the screen, log in again and go on. If it happens a third time, stop testing: finish report.md and findings.json with what you have.

## Extra commands for this round
- `bash scripts/web/gesture.sh upload X Y FILE`: taps X Y and, when a file picker opens, picks FILE. FILE is one of the prepared test files (every picture says "TEST AI"): photo.jpg (normal photo), photo.png, big-photo.jpg (about 15 MB, 12 megapixels), empty.jpg (0 KB), text-renamed.jpg (a text file named .jpg), random-bytes.jpg (random content), document.pdf, notes.txt. Nothing else can be uploaded.
- `bash scripts/web/gesture.sh offline on`, then `offline off`: the device loses its network, then gets it back. Always turn it back on right after the check.
- `bash scripts/web/gesture.sh font 1.3`, then `font 1`: bigger text, like a big font size setting, then normal again. A reload undoes it.
- `bash scripts/web/gesture.sh url https://app.mobilepraman.com/...`: opens an address of the app directly.

## HARD RULES (live system: whatever the demo shop sends really goes out)
- Phone number fields: only these test values: `abcd`, `@#$%`, `12345`, `0123456789`, `1234567890123`. NEVER any number that starts with 6, 7, 8 or 9, in any field. The one exception is the demo login number on the login screen.
- NEVER press a final "send", "send OTP", "send link", "verify", "invite", "share", "WhatsApp" or "SMS" button (the login button is the one exception).
- NEVER pay: no plan, no credits, no payment page.
- Aadhaar, PAN, GST, bank, IFSC, UPI and other ID fields: only obviously wrong short values (`12`, `abcd`) to see the field's own check. NEVER a full-length number, NEVER press verify, NEVER start Aadhaar / DigiLocker KYC or e-Sign. Where a flow reaches Aadhaar or KYC, stop there: that is the end of that flow.
- Credits: where the app says a step uses a credit, or asks you to recharge, stop that flow there and write it down. IMEI check: at most one, with the made-up IMEI 490154203237518 (wrong formats like `12345` or `abcd` are fine to see the field's check).
- Records: you may save new records, but only with a name that starts with "TEST AI" and only with the test phone values above. You may edit or delete only TEST AI records. NEVER edit or delete any other record, the account, the owner's mobile number, the login or the shop's settings.
- Quick repeated taps on a save button: at most 3 taps in a row, at most twice in this run. No load testing.
- Uploads: only with the upload command and its prepared files.
- If a button's effect is unclear (it may cost money, contact someone or change data), do not press it: write it down and move on.

## How to break things (on every screen of your part)
- Empty form: press save or next with nothing filled in. Then each field with wrong data: letters in number fields; `-500`, `0`, `99999999999` and `12.345` in prices and amounts; a future date and a very old date; 300 characters in a name; a name with an apostrophe, Hindi text, emoji and `<b>x</b>`; only spaces.
- Leave a form half-filled: back, reload, then open it again. Is the data kept or lost, and does the app warn you?
- Network: `offline on`, press save or next, screenshot, `offline off`, screenshot. Does the app say what happened? Is the record saved once, twice or not at all?
- Double save: tap save 3 times quickly (twice in the run). One record, or duplicates?
- Search and filters: empty search, one letter, `%`, `'`, `*`, 200 characters, a filter with no results, a date range that ends before it starts.
- Uploads: try the prepared files wherever the app takes a file (photo of the phone, ID, bill). Does it accept the file, refuse it clearly, hang or break?
- Slow screens: write how many seconds they took (from the time between screenshots).

## Your part (by PERSONA)
- `dukaan` (Android phone, Chrome): purchase and sale/billing forms; lot purchase (several phones from one seller) as far as Aadhaar or a credit; all upload tests; network off in the middle of a save.
- `dukaan-iphone` (iPhone, Safari): the repair flow (new job sheet, checks, status, handover) as far as Aadhaar or a credit; switch the language in the middle of a form (is the data kept?); `font 1.3` on 3 to 4 key screens; uploads with photo.jpg, big-photo.jpg and empty.jpg. At the end, the logout checks: while logged in, write down 3 to 4 inner addresses of the app (screen.py prints the address); log out; then press back, reload, and open each inner address with `url`. Does any page or data of the shop show without login?
- `dukaan-laptop` (laptop, Chrome, big screen): every menu on a big screen (layout, wide tables, empty space, sideways scrolling); break the search, filters, date ranges and reports; stock and settings screens (read only); press Enter in half-filled forms (does it submit?); double-click save; uploads with the wrong types (notes.txt, document.pdf, text-renamed.jpg).
When your part is done, break any screen the others do not cover (dashboard, stock, reports, staff, help).

## Budget and report
- About 100 commands (screen.py, gesture.sh and type.py calls), then stop testing and finish the report. Stop earlier only if the app is down.
- Write the report AS YOU GO: create results/<persona>/report.md with the Write tool at your first finding, then add each new finding with Edit right away. The run can stop without warning when the budget runs out.
- Write in English. For each finding: device and browser, screen, What I did, What happened, What should happen, severity (blocker / major / minor / cosmetic), screenshot numbers.
- At the end: order the findings (blockers and majors first), add a 5-line summary and a score /10, write results/<persona>/findings.json as in AGENT_BRIEF.md, and log out.
