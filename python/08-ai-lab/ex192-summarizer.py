# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 192: The Summarizer
# MODULE: AI Lab | TOPIC: Anthropic SDK, Prompt Engineering, Structured Output
# ═══════════════════════════════════════════════════════
#
# ─────────────────────────────────────────────
# 🔑 SETUP:
# 1. pip install anthropic
# 2. export ANTHROPIC_API_KEY="your-key-here"
#    (Get free key at console.anthropic.com)
# ─────────────────────────────────────────────
#
# 📖 THE STORY:
# Your reading assistant helps busy professionals who can't read everything.
# They paste long text and get back a structured summary: one headline sentence,
# three bullet key points, and one key takeaway. The secret is a precise prompt
# that forces Claude to follow your exact output format every time.
#
# 🎯 YOUR MISSION:
# 1) Hardcode a long sample text (10+ sentences) — a news article or tech paragraph
# 2) Build a prompt: "Summarize in this exact format:\nHEADLINE: ...\nKEY POINTS:\n• ..."
# 3) Call Claude and print the result cleanly
# 4) Try with 2 different text types (news article + technical paragraph)
# 5) Parse the structured output — extract just the HEADLINE line
#
# 💡 HINT: Putting the format template in the prompt and saying "this exact format"
#          dramatically increases compliance. Claude is good at following templates.
#
# ────────────────────────────────────────────────────
# ✏️  YOUR CODE BELOW:
# ────────────────────────────────────────────────────




# ═══════════════════════════════════════════════════════
# 📖 ANSWER — Only peek after you've genuinely tried!
#
#
#
#
#
# ────────────────────────────────────────────────────
import anthropic
import os
import sys

def check_api_key():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("❌ ANTHROPIC_API_KEY not set.")
        print("   Run: export ANTHROPIC_API_KEY='your-key-here'")
        sys.exit(1)

check_api_key()

client = anthropic.Anthropic()

# ─── Sample Texts ───────────────────────────────────────────────────────────

NEWS_ARTICLE = """
Scientists at the University of Cambridge have developed a new type of solar panel
that can generate electricity even on cloudy days. The breakthrough uses a novel
perovskite material that absorbs a broader spectrum of light than traditional silicon
cells. In lab tests, panels using this material achieved 31% efficiency — surpassing
the 29% theoretical limit of silicon. The team spent seven years perfecting the
manufacturing process to prevent the material from degrading in humid conditions.
Lead researcher Dr. Elena Vasquez said the discovery could cut the cost of solar
energy by up to 40% within the next decade. The technology has already attracted
£50 million in private investment from three major energy companies. Commercial
panels using the new material could reach the market by 2027, according to the
university's technology transfer office. Critics note that perovskite panels have
failed to scale up before, but the Cambridge team's new encapsulation technique
addresses the key stability problem. If successful, the panels could power 200 million
homes that currently cannot afford solar installations.
"""

TECH_PARAGRAPH = """
Kubernetes is an open-source container orchestration platform originally developed
by Google and now maintained by the Cloud Native Computing Foundation. It automates
the deployment, scaling, and management of containerized applications across clusters
of machines. A Kubernetes cluster consists of a control plane and a set of worker nodes.
The control plane maintains the desired state of the cluster, while worker nodes run
the actual application containers. Pods are the smallest deployable units in Kubernetes,
typically containing one or more containers that share networking and storage resources.
Deployments manage pod replicas and enable rolling updates with zero downtime. Services
provide stable network endpoints for pods, which may be created and destroyed frequently.
ConfigMaps and Secrets manage configuration data separately from application code.
Kubernetes has become the dominant orchestration platform for production workloads,
with over 5.6 million developers using it globally according to the 2023 CNCF survey.
Its declarative configuration model means you describe what you want, and Kubernetes
figures out how to achieve and maintain that state.
"""

# ─── Summarizer ─────────────────────────────────────────────────────────────

SUMMARY_PROMPT_TEMPLATE = """Summarize the following text in this EXACT format (no deviations):

HEADLINE: [One sentence capturing the single most important point]

KEY POINTS:
• [Key point 1 — specific and concrete]
• [Key point 2 — specific and concrete]
• [Key point 3 — specific and concrete]

TAKEAWAY: [One sentence a busy executive should remember]

Text to summarize:
{text}"""

def summarize(text: str, label: str) -> str:
    """Call Claude to summarize text in the structured format."""
    prompt = SUMMARY_PROMPT_TEMPLATE.format(text=text.strip())
    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=512,
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text

def extract_headline(summary: str) -> str:
    """Parse out just the HEADLINE line from a structured summary."""
    for line in summary.splitlines():
        if line.strip().startswith("HEADLINE:"):
            return line.replace("HEADLINE:", "").strip()
    return "(headline not found)"

def print_summary(label: str, text: str, summary: str):
    word_count = len(text.split())
    print(f"\n{'═' * 60}")
    print(f"  📄 {label}  ({word_count} words → structured summary)")
    print(f"{'═' * 60}")
    print(summary)
    print(f"\n  🏷️  HEADLINE ONLY: {extract_headline(summary)}")

# ─── Run Both Texts ─────────────────────────────────────────────────────────

print("📚 THE SUMMARIZER")
print("Sending texts to Claude for structured summarization...\n")

texts = [
    ("News Article: Cambridge Solar Breakthrough", NEWS_ARTICLE),
    ("Tech Explainer: Kubernetes Overview",        TECH_PARAGRAPH),
]

for label, text in texts:
    try:
        print(f"⏳ Summarizing: {label}...")
        summary = summarize(text, label)
        print_summary(label, text, summary)
    except anthropic.APIError as e:
        print(f"❌ API error for '{label}': {e}")

print(f"\n\n✅ Summarization complete.")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Prompt engineering — telling Claude "this EXACT format" enforces structure
# ✅ Template strings — f-strings / .format() to inject dynamic content into prompts
# ✅ Parsing Claude's output — splitting on newlines to extract specific fields
# ✅ Structured output — making AI responses machine-readable, not just human-readable
#
# 🔗 BUILDS ON: Exercise 191 (Anthropic SDK basics, client setup)
# 🚀 NEXT: Exercise 193 — The Mood Detector
