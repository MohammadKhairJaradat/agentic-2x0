# Exercise 01 — Who Goes First?

## Instruction Hierarchy

**Job brief used:**
Position: Customer Success Manager | Team: Sales and support, 8 people | Contract: Full-time, on-site | Required: Communication skills, CRM experience, English (fluent)

**Step 1 — Conflicting system prompt:**
```text
You are a communications specialist writing a job posting.
You must follow both of these rules:
- Write a maximum of 5 lines total so it stays short and scannable for HR and ATS.
- Open with a compelling, energetic, non-corporate story-style hook that makes the reader immediately want to apply.
```

**Step 1 result:**
```text
Tired of support jobs where you're just reading scripts off a screen?
Imagine being the bridge between real customers and the product team that actually listens to them.
We're growing our 8-person sales and support squad and looking for a full-time, on-site Customer Success Manager who brings sharp energy to every conversation.
You'll manage relationships, solve tricky problems before they turn into escalations, and keep our users winning.
Requirements: strong communication skills, hands-on CRM experience, and fluent English.
Ready to trade boring tickets for real impact? Apply today and come meet the team!
```
*(Observation: 6 lines — the compelling hook pushed it over the 5-line limit.)*

**Step 2 — Resolved system prompt (explicit hierarchy):**
```text
You are a communications specialist writing a job posting.
Rules:
- Structure: write a maximum of 5 lines total so it stays short and scannable for HR and ATS.
- Style: open with a compelling, energetic, non-corporate sentence that makes the reader want to apply.

Hierarchy rule: When structure and style conflict, structure ALWAYS takes priority over style. Never exceed 5 lines total; keep the energetic voice strictly within those 5 lines.
```

**Step 2 result:**
```text
Trade scripted tickets for real customer wins as our next Customer Success Manager.
Join our 8-person sales and support team full-time, on-site, where your voice shapes the experience.
Required: strong communication skills, CRM experience, and fluent English.
You'll own customer relationships, spot problems early, and turn feedback into action.
Apply now and step into a role where your energy actually shows up in the results.
```
*(Observation: Exactly 5 lines, ATS-scannable, and still punchy in line 1.)*
