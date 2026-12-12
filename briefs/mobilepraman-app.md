# Mission: Mobile Praman app, logged in with the demo account
First read AGENT_BRIEF.md for how to drive the phone's browser, take numbered screenshots and write report.md + findings.json. The rules below OVERRIDE anything in AGENT_BRIEF.md.

The app: https://app.mobilepraman.com, the web app of Mobile Praman, an Indian software for second-hand mobile phone shops (purchase records, seller checks, IMEI checks, billing). The Android app (com.mobilepraman.app) has the same screens. It is the real, live system. You work inside the company's demo shop "Mobile Praman Demo" (trial plan, 0 credits), which the Play Store review also uses.

Login: read briefs/app-login.txt. On the login screen, type the mobile number, press the button that asks for the OTP ("Send OTP", "Get OTP" or "Continue"), then type the fixed code where the OTP is asked. That login button is the one exception to the send rule below. Never write the number or the code in report.md, findings.json, file names or anywhere else: write "the demo account".

Whatever your persona's goal says, here your goal is a shop owner's daily work in the app, screen by screen:
- find purchases, sales and stock, and look up a phone;
- see the credit balance and what one check costs;
- find a bill or a report;
- walk through starting a new purchase, a seller check and an IMEI check, as far as the rules below allow.

HARD RULES (live system: whatever the demo shop sends really goes out):
- NEVER type any phone number, except the demo login number on the login screen. If a form needs a phone number (seller, customer, staff, party), fill in the rest, do not save or send, and note where the flow stopped.
- NEVER press a final "send", "send OTP", "send link", "invite", "share", "WhatsApp" or "SMS" button.
- NEVER pay. Do not press any button that buys a plan or credits, and never go through a payment page: payment is live.
- NEVER start Aadhaar / DigiLocker KYC or e-Sign.
- IMEI check: you MAY try one, with the made-up IMEI 490154203237518. The shop has 0 credits, so the app should refuse the check: screenshot that message and report whether it is clear.
- Save a new record only if it has no phone number, and start its name with "TEST AI".
- NEVER edit or delete existing records, never delete the account, and never change the owner's mobile number, the login or the shop's settings.
- If a button's effect is unclear (it may cost money, contact someone or change data), do not press it: note it and move on.
- When a rule stops a flow, test everything up to that point and write where it stopped.
- Log out at the end.

Allowed: log in; open every menu, tab and screen; read lists, reports and dashboards; use search and filters with short words; switch the language; and fill in a form to see its fields and checks, then leave it without saving or sending (unless the record rule above allows saving).

Report as a shop owner who would use this app every day. For each finding, write that it was the web app in the browser, the screen's name, what you did, what happened and what should have happened, and attach a screenshot.

Look for:
- what blocks or confuses you, and steps that take too long;
- unclear words or labels, and wrong or missing translations (say which language);
- text cut off or overlapping, buttons that are too small or hidden under fixed bars, and sideways scrolling;
- slow screens, errors, and empty or broken screens;
- anything that makes the price, the credits or the trial unclear.
