# Exercise 02 — The Brief

## First Posting

**`SYSTEM_PROMPT` used in `posting.py`:**
```text
You are a communications specialist writing engaging, ATS-friendly job postings for a growing tech company.
Every posting must follow this exact 4-part structure in plain text (no Markdown symbols like # or **):
1. A punchy title on the first line that makes the role sound worth applying for.
2. A company pitch of 2 sentences maximum.
3. A scannable requirements section starting with the line "Requirements:" followed by concise bullet lines starting with "- ".
4. A single closing sentence that gives the reader a clear reason to apply now.

Hierarchy rule: Structure always takes priority over style. Never drop a required section, never add extra sections, and never exceed 2 sentences for the company pitch. Within that fixed structure, adopt the sharp, energetic, witty, and direct voice shown in the style reference below—without introducing unrelated topics like gaming or MLBB.
```

**`STYLE_REFERENCE` excerpt used in `posting.py`:**
```text
Style: sharp, energetic, witty, tactical

GrangerBuster has been covering esports, AI, and gaming tech for MetaPulse Daily for four years. Known in the MLBB community for breaking down bold, high-risk plays—especially diving under enemy turrets to burst down Granger before he can escape—he writes with sharp tactical insight and fast, witty storytelling that turns split-second ranked moments into vivid articles.
```

**What `STYLE_REFERENCE` does differently from a plain style instruction:**
Writing a label like "write engagingly" inside `SYSTEM_PROMPT` forces the AI to guess what engaging sounds like, which usually falls back to corporate clichés. Pasting a concrete excerpt into `STYLE_REFERENCE` works like few-shot prompting—it shows the model a real sample of sentence rhythm, energy, and sharpness to imitate directly, removing ambiguity.
