# Payment Page for countingtocalculus.org: Instructions for the Web Designer

- **Client:** Amos Tarfa, Counting to Calculus (Learning Institute For Excellence LLC)
- **Questions and approvals:** support@countingtocalculus.org · 612-616-9899
- **Goal:** put the tuition payment page on the company website, so families can pay at **https://countingtocalculus.org/pay**

Payments are handled entirely by Stripe. The page only holds buttons that link to Stripe's secure checkout. There is no shopping cart, no plugin, no database, and no API key or password anywhere in these files.

---

## 1. What is in this package

| File | What it is |
|---|---|
| `pay/index.html` | The complete payment page, one self-contained file. Upload it as-is to make **countingtocalculus.org/pay/**. |
| `embed-snippet.html` | The same payment options as a block you paste into an existing page in a site builder (WordPress, Wix, Squarespace and so on). Use this if the site isn't hosted as files. |
| `STRIPE_LINKS.md` | Every live payment link with its price. Use it to check that each button points to the right link. |
| `preview-phone.png`, `preview-desktop.png` | How the page should look |
| `WEB_DESIGNER_INSTRUCTIONS.md` / `.pdf` | This document |

---

## 2. Choose ONE way to install it

### Option A: the site is hosted as files (cPanel, Bluehost, FTP)
1. Open the site's **File Manager**, or connect by FTP, and go to the website's root folder (usually `public_html`).
2. Create a folder called `pay`.
3. Upload `pay/index.html` into that folder.
4. Open **https://countingtocalculus.org/pay/** and check it against `preview-desktop.png` and `preview-phone.png`.

### Option B: the site is built with a site builder

| Builder | Steps |
|---|---|
| **WordPress** | Pages → Add New, titled "Pay Tuition", with the slug set to `pay`. Add a **Custom HTML** block and paste the whole contents of `embed-snippet.html`. Publish. |
| **Wix** | Add a page called "Pay". Add → Embed Code → **Embed HTML**, paste the snippet, then stretch the box to full width and enough height to show everything. |
| **Squarespace** | Add a page with the URL slug `/pay`. Add a **Code** block, paste the snippet, and turn off "Display source". |
| **Other builders** | Use the "HTML", "Embed" or "Custom code" element. |

The snippet carries its own styles, all prefixed `ctc-`, so it won't change the rest of the site. It uses no JavaScript.

### Then
- Add a **"Pay Tuition"** link to the site's main menu or footer that points to `/pay`.
- Optionally, add a "Pay Tuition" button on the home page or the classes page.

---

## 3. What is on the page (do not change prices or links without approval)

**Monthly subscriptions.** Each one charges today, then every month until the family cancels.
- **2026 Special: Live Class**, $200/month
- **Live Class**, $300/month per subject
- **Small Group** (Maths + a science, 4–6 students), $750/month

**Prepaid year.** Each one charges once a year and renews yearly.
- Live Class $3,300
- Small Group $8,750

**Thanksgiving offer.** One-time payments for current families, ending **Cyber Monday, 30 November 2026**.

| Current plan | One payment | Instead of | Covers |
|---|---|---|---|
| $200/month | $1,050 | $1,200 | January to June |
| $300/month | $1,700 | $1,950 | December to June |
| $350/month | $1,975 | $2,275 | December to June |
| $400/month | $2,250 | $2,600 | December to June |

**After 30 November 2026, remove the Thanksgiving section.** In both files it sits between these two comments, so delete everything from the first to the second:
```
<!-- THANKSGIVING OFFER START ... -->
<!-- THANKSGIVING OFFER END -->
```

---

## 4. Rules

1. **Don't edit, shorten or replace the `https://buy.stripe.com/...` links.** They are live and tied to the business's Stripe account. Check them against `STRIPE_LINKS.md`.
2. **Prices and offer wording change only with written approval** from Amos.
3. You may adjust fonts, spacing and colours to match the site. Keep the brand colours:

   | Colour | Code |
   |---|---|
   | Navy | `#0B2470` |
   | Gold | `#F5B70A` |
   | Orange | `#E8762B` |
   | Cream | `#F7F4EC` |

4. **No tracking scripts, pop-ups or chat widgets** on this page without approval.
5. **The page must work on a phone at 360–390px wide** with no sideways scrolling.

---

## 5. Test before you hand it over (about 5 minutes)

1. **https://countingtocalculus.org/pay/** opens with the padlock (https).
2. Click **every** button. Each one should open a Stripe checkout page showing the matching price and plan name. **Don't complete a payment.** Close the tab.
3. On the page itself (Option A only), the **Monthly / Prepaid year** switch changes the prices and buttons on the Live Class and Small Group cards.
4. Check the page on a phone and a laptop, in Chrome and in Safari.
5. Check that the "Pay Tuition" menu link works from the home page.
6. Tell Amos it's live, and send him the address.
