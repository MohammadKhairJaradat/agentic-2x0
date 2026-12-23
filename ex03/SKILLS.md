# SKILLS.md — Communications

## Persona Combination

**What worked, what conflicted, how Test C compares (3 sentences):**
Combining the HR rules and the GrangerBuster journalist voice worked because Test C kept a clear role overview and bulleted requirements while sounding much more human and energizing than Test A. The main conflict was that the journalist persona wanted vivid storytelling, jokes, and long punchy hooks, while the HR prompt pushed for terse, rigid, ATS-safe lines with zero flair. Test C sat right in the middle—much more engaging to apply to than the dry HR notice in Test A, and far more structured and practical than the free-form feature-style pitch in Test B.

**Which instruction the AI prioritized in Test C (1 sentence):**
Without an explicit hierarchy rule, the AI leaned slightly toward the journalist style in the opening lines and relaxed the strict HR line formatting.

---

## Instruction Hierarchy

**What changed and why hierarchy matters (2 sentences):**
In Step 1, the AI tried to chase the engaging hook and spilled past the 5-line limit, proving that competing goals create unpredictable trade-offs. In Step 2, adding one explicit priority sentence forced the AI to respect the 5-line ceiling first and keep the punchy voice inside those tight borders.

**Which instruction takes priority in a job posting, and why (1 sentence):**
Structure should generally take priority over style in a job posting, because a posting that drops key details or breaks ATS parsing fails its core job even if the writing sounds great.

---

## First Posting

**Why I chose that specific excerpt as style reference (1 sentence):**
I picked GrangerBuster's `Style` line and short bio because it packs the sharp, energetic, witty rhythm of the voice into one tight paragraph without bringing in an entire unrelated article.

**How the style reference changed the output (2 sentences):**
Instead of sounding generically "upbeat" like a standard corporate ad, the posting picked up shorter, punchier phrasing and sharper verbs that match the reference excerpt's tempo. Because I paired the reference with an explicit rule to avoid gaming/MLBB topics, the voice transferred cleanly into a real Backend Developer posting while keeping every ATS-friendly section intact.

---

## Publish It

**What surprised me about how the AI handled the language change (2 sentences):**
What surprised me most about switching to Arabic (`العربية`) was that the 4-part structure stayed rock solid, yet literal translation made the sharp English voice feel slightly stiff unless I explicitly asked for natural, modern Arabic. Once I specified natural Arabic tone and an Arabic header (`المتطلبات:`), both the energy and the right-to-left scannability felt like the same company speaking to a different region.

**3 tips for consistent content across different inputs:**
1. **Lock the structure first with an explicit hierarchy rule.** When you run one prompt across totally different roles (technical, creative, leadership), explicitly telling the AI that structure beats style stops the tone from swallowing required sections.
2. **Separate voice from topic when using a style reference.** A great excerpt gives you rhythm and energy, so add one short guardrail telling the model to borrow the voice without dragging in unrelated subject matter from the sample.
3. **Adapt language prompts for natural phrasing, not word-for-word translation.** Translating the output rules and section headers (like `المتطلبات:`) plus asking for native, natural tone keeps brand voice alive across languages instead of sounding robotic.
