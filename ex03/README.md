# Exercise 03 — Publish It

## Publish It

**Which job was hardest to adapt to the combined style, and why:**
`Head of Customer Success` was the hardest role to adapt because a sharp, high-energy, slightly witty voice fits a hands-on Backend Developer or Brand Designer naturally, but it can easily sound too casual for a strategic leadership role managing five CSMs. To make it work without losing brand consistency, I kept the hierarchy rule tight and let the sharp, direct energy show up as confident clarity rather than jokes.

**What changed in the system prompt to add the Arabic language version:**
I created a dedicated `SYSTEM_PROMPT_AR` in `posting.py` that keeps the exact same 4-part structure, 2-sentence pitch cap, hierarchy rule, and `STYLE_REFERENCE`, while explicitly instructing the AI to write in natural, modern Arabic (not literal word-for-word translation), replace `Requirements:` with `المتطلبات:`, and keep technical terms accurate. I also updated `HTML_TEMPLATE` and `generate_html()` in `posting.py` to loop through all 3 briefs for both English and Arabic (6 API calls total) and render the Arabic section in right-to-left (`dir="rtl"` via `.rtl-section`).
