# Daily value flyers: Tools for Mastering Mathematics & Science from AmosTheMathGuy

One flyer a day that teaches something useful: a rule or formula, a worked example, why it works (or why it matters), a note from history, and a "Try it" question that invites comments.

- **Size:** 1080 × 1350 (4:5). Works on Facebook, Instagram and LinkedIn.
- **Footer on every flyer:** YouTube, Instagram and Facebook icons, "AmosTheMathGuy", and **AmosTheMathGuy.com**.
- **Colours:** navy #0B2470, royal blue #1F45C8, gold #F5B70A, orange #F28C28 (science tag), white.
- **Content:** `flyers.json`, one entry per flyer (id, kind MATH TOOL / SCIENCE TOOL, title, formula or rule, example, why, history, try).
- **Build:** `node render.js` writes `png/TMM_flyer_<id>.png`. `node render.js 07` builds one. It warns if a flyer's text overflows.
- **Preview of all flyers:** `all_14_preview.jpg`

## Posting
- One flyer a day, Monday to Friday, plus Sunday if there's room.
- Math flyers go on Counting To Calculus FB and IG @thelifellc. Science flyers go on Learning Institute FB and IG.
- On Tuesdays, also post a teacher-facing flyer on LinkedIn (no prices).
- Flyers count toward the **2 posts per day per channel** limit. On a full day, post the flyer as an Instagram/Facebook Story or move it to the next day with room.
- **Caption:** "Save this for homework time 📌" + the Try-it question + "Answer in the comments" + AmosTheMathGuy.com.
- **The next day:** reply under the post with the answer to the "Try it" question.
- **Answers for flyers 01–14:**

| Flyer | Answer |
|---|---|
| 01 | No: the digit sum is 21, not a multiple of 9 |
| 02 | 4 |
| 03 | 1,275 |
| 04 | 3 |
| 05 | 4,225 |
| 06 | 4 hours |
| 07 | 10 |
| 08 | Density 2.5 g/cm³, so it sinks |
| 09 | 10 |
| 10 | 45° |
| 11 | 20 N |
| 12 | −2 |
| 13 | 3 A |
| 14 | ≈ 314 cm² |

## January 2027 batch (flyers 15–34)
Preview: `january_preview.jpg`. Flyers 11–14 are held in reserve.

| Flyer | Topic | Answer |
|---|---|---|
| 15 | Place value | 6,000 |
| 16 | Fractions → decimals → percents | 62.5% |
| 17 | GCF and LCM | GCF 4, LCM 40 |
| 18 | Adding negative numbers | −4 |
| 19 | Ratios and proportions | 35 km |
| 20 | Mean, median and mode | 5 |
| 21 | Laws of exponents | 1,000 |
| 22 | Scientific notation | 4.5 × 10⁴ |
| 23 | Solving equations | x = 7 |
| 24 | Distributive property | 918 |
| 25 | Angles in a triangle | 55° |
| 26 | Area of a triangle | 35 |
| 27 | Circumference | ≈ 31.4 m |
| 28 | Simple interest | ₦10,000 |
| 29 | Probability | 12/30 = 2/5 = 40% |
| 30 | Celsius to Fahrenheit (science) | 77 °F |
| 31 | Work (science) | 60 J |
| 32 | Wave equation (science) | 10 m/s |
| 33 | Momentum (science) | 300 kg·m/s |
| 34 | Pressure (science) | 200 Pa |

## Portraits from history
Flyers about a person carry a public-domain portrait (or, for the Babylonians, a photo of a clay tablet) in the header, with the name and dates, and a credit line at the bottom: "Image: …, public domain, via Wikimedia Commons".
- `portraits.json` maps each flyer to its Commons file and records the licence checked (all "Public domain").
- The images themselves are in `portraits/`.
- To add one, find the file on commons.wikimedia.org, confirm its licence reads "Public domain", and add an entry to `portraits.json`.
