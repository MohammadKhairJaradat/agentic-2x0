"""
posting.py
----------
Base script for Agentic 2x0 - Two Minds, One Voice

This script:
  1. Loads your API key from the .env file
  2. Reads job briefs from jobs.txt
  3. Sends each brief to the AI with your combined prompts
  4. Injects the results into index.html as job postings

Unlike profile.py from the previous project, this script has THREE sections
to fill in: a system prompt, a style reference, and a user prompt.

Your only task: fill in those three sections below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 posting.py
"""

import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "llama-3.3-70b-versatile"
TEMPERATURE    = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS     = 600

SCRIPT_DIR               = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE         = os.path.join(SCRIPT_DIR, "index.html")
HTML_ENGLISH_PLACEHOLDER = "<!-- ENGLISH_POSTINGS -->"
HTML_ARABIC_PLACEHOLDER  = "<!-- ARABIC_POSTINGS -->"
JOBS_FILE                = os.path.join(SCRIPT_DIR, "jobs.txt")
JOB_SEPARATOR            = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
    <style>
        .section-heading {
            font-family: var(--font-serif);
            font-size: 1.6rem;
            color: var(--color-ink);
            margin: 2rem 0 1rem;
            padding-bottom: 0.4rem;
            border-bottom: 2px solid var(--color-accent);
        }
        .section-heading:first-of-type {
            margin-top: 0;
        }
        .rtl-section {
            direction: rtl;
            text-align: right;
        }
        .rtl-section .posting {
            border-left: 1px solid var(--color-rule);
            border-right: 5px solid var(--color-accent);
        }
    </style>
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
        <h2 class="section-heading">English Postings</h2>
        <div class="postings-list">
            <!-- ENGLISH_POSTINGS -->
        </div>

        <h2 class="section-heading">Arabic Postings (العربية)</h2>
        <div class="postings-list rtl-section">
            <!-- ARABIC_POSTINGS -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.

    Note: temperature is set to 0.5 here — a balance between
    the creativity needed for engaging copy (higher temp)
    and the consistency needed for structured output (lower temp).
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """
    Read job briefs from a text file.
    Briefs are separated by '---' on its own line.
    Returns a list of brief strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as posting.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split only on '---' that stands alone on its own line; ignore comment lines
    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================

def format_postings(postings: list, label_prefix: str = "Position") -> str:
    """Format a list of posting strings into HTML <div class='posting'> blocks."""
    html_postings = []
    for i, posting_content in enumerate(postings, start=1):
        lines = posting_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        html_postings.append(
            f'        <div class="posting">\n'
            f'            <div class="posting-number">{label_prefix} {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )
    return "\n\n".join(html_postings)


def generate_html(en_postings: list, ar_postings: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Regenerate index.html from HTML_TEMPLATE, injecting both English and Arabic job postings.
    Overwrites any existing file — safe to run multiple times.
    """
    html = HTML_TEMPLATE.replace(HTML_ENGLISH_PLACEHOLDER, format_postings(en_postings, "Position"))
    html = html.replace(HTML_ARABIC_PLACEHOLDER, format_postings(ar_postings, "الوظيفة"))

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(en_postings)} English + {len(ar_postings)} Arabic posting(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# This script has THREE sections to fill in:
#
# SYSTEM_PROMPT      The rules the AI must follow: structure constraints
#                    from your HR SKILLS.md and your hierarchy instruction
#                    (which takes priority when style and structure conflict).
#
# STYLE_REFERENCE    Paste the most relevant part of your journalist
#                    SKILLS.md here — your bio, persona description, or
#                    the system prompt you used in the first project.
#                    This excerpt is added directly to the system prompt,
#                    giving the AI a concrete example to model from.
#
# USER_PROMPT_TEMPLATE  The actual request for each job brief.
#                    Like in the previous project, {job_brief} is replaced
#                    automatically with each brief at runtime.
#
# Reminder: temperature is 0.5 — balanced between style and structure.
#           You have 50 free API calls per day.
# ============================================================

SYSTEM_PROMPT = """
You are a communications specialist writing engaging, ATS-friendly job postings for a growing tech company.
Every posting must follow this exact 4-part structure in plain text (no Markdown symbols like # or **):
1. A punchy title on the first line that makes the role sound worth applying for.
2. A company pitch of 2 sentences maximum.
3. A scannable requirements section starting with the line "Requirements:" followed by concise bullet lines starting with "- ".
4. A single closing sentence that gives the reader a clear reason to apply now.

Hierarchy rule: Structure always takes priority over style. Never drop a required section, never add extra sections, and never exceed 2 sentences for the company pitch. Within that fixed structure, adopt the sharp, energetic, witty, and direct voice shown in the style reference below—without introducing unrelated topics like gaming or MLBB.
"""

SYSTEM_PROMPT_AR = """
You are a communications specialist writing engaging, ATS-friendly job postings for a growing tech company in natural, modern Arabic (العربية).
Do NOT translate word-for-word; adapt the wording so it reads smoothly and energetically to Arabic-speaking candidates while keeping technical terms (such as Python, Go, Docker, Figma, CRM) accurate.
Every posting must follow this exact 4-part structure in plain text (no Markdown symbols like # or **):
1. A punchy Arabic title on the first line that makes the role sound worth applying for.
2. A company pitch in Arabic of 2 sentences maximum.
3. A scannable requirements section starting with the exact line "المتطلبات:" followed by concise Arabic bullet lines starting with "- ".
4. A single closing sentence in Arabic that gives the reader a clear reason to apply now.

Hierarchy rule: Structure always takes priority over style. Never drop a required section, never add extra sections, and never exceed 2 sentences for the company pitch. Within that fixed structure, keep the sharp, energetic, witty, and direct voice shown in the style reference below—without introducing unrelated topics like gaming or MLBB.
"""

STYLE_REFERENCE = """
Style: sharp, energetic, witty, tactical

GrangerBuster has been covering esports, AI, and gaming tech for MetaPulse Daily for four years. Known in the MLBB community for breaking down bold, high-risk plays—especially diving under enemy turrets to burst down Granger before he can escape—he writes with sharp tactical insight and fast, witty storytelling that turns split-second ranked moments into vivid articles.
"""

USER_PROMPT_TEMPLATE = """
Here is the job brief to turn into a posting:

{job_brief}

Apply the structure and style from your instructions.
The posting must feel like it was written by the same person as all the others.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    jobs = load_jobs()
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")
    print(f"  Generating English and Arabic versions ({len(jobs) * 2} API calls total)...\n")

    # Build the full system prompts combining rules and style reference
    full_system_prompt_en = SYSTEM_PROMPT.strip() + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()
    full_system_prompt_ar = SYSTEM_PROMPT_AR.strip() + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()

    en_postings = []
    for i, brief in enumerate(jobs, start=1):
        print(f"  [English] Processing job {i}/{len(jobs)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(job_brief=brief)
        en_postings.append(call_ai(full_system_prompt_en, user_prompt))

    ar_postings = []
    for i, brief in enumerate(jobs, start=1):
        print(f"  [Arabic]  Processing job {i}/{len(jobs)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(job_brief=brief)
        ar_postings.append(call_ai(full_system_prompt_ar, user_prompt))

    print()
    generate_html(en_postings, ar_postings)
