# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 198: The Document Q&A
# MODULE: AI Lab | TOPIC: Anthropic SDK, RAG Pattern Basics, File I/O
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
# Your company's HR assistant answers employee questions strictly from
# the policy handbook — no guessing, no hallucinating. If the answer
# isn't in the document, it says so. This pattern (grounding an AI in
# a specific document) is the foundation of RAG (Retrieval-Augmented
# Generation), the technique behind enterprise AI search products.
#
# 🎯 YOUR MISSION:
# 1) Write a sample company policy document (300+ words, multiple sections)
#    to a file called "company_policy.txt"
# 2) Read the file and pass its contents into the system prompt
# 3) System: "Answer ONLY based on the document. If not found, say so."
# 4) While loop for user questions (type 'quit' to exit)
# 5) Track: how many questions were answered vs. "not in document"
#
# 💡 HINT: Putting the entire document in the system prompt is the simplest
#          RAG pattern. For larger docs you'd need chunking + vector search,
#          but for <100KB of text, this works beautifully.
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

# ─── Create the Sample Policy Document ─────────────────────────────────────

POLICY_DOCUMENT = """ACME CORPORATION — EMPLOYEE HANDBOOK
Version 3.2 | Effective January 1, 2025
==================================================

SECTION 1: WORKING HOURS AND ATTENDANCE
----------------------------------------
Standard working hours are Monday through Friday, 9:00 AM to 5:30 PM local time.
All full-time employees are entitled to a 30-minute unpaid lunch break and two
15-minute paid breaks per day. Remote employees must be available and responsive
during core hours (10:00 AM – 3:00 PM) regardless of time zone.

Attendance is tracked via the company's HR portal. Employees must notify their
direct manager at least 1 hour before their shift starts if they are unable to
attend. Three unexplained absences within a 90-day period will trigger a formal
performance review.

SECTION 2: PAID TIME OFF (PTO)
--------------------------------
Full-time employees accrue PTO at the following rates:
  - Year 1–2:   15 days per year (1.25 days per month)
  - Year 3–5:   20 days per year (1.67 days per month)
  - Year 6+:    25 days per year (2.08 days per month)

PTO requests must be submitted via the HR portal at least 5 business days in
advance for absences of 3 days or less. For absences longer than 3 days,
two weeks' notice is required. A maximum of 10 unused PTO days may be carried
over into the following calendar year. Remaining days are forfeited.

Part-time employees (working 20+ hours/week) accrue PTO at 50% of the full-time rate.

SECTION 3: EQUIPMENT AND REMOTE WORK
--------------------------------------
The company provides a laptop computer, external monitor, keyboard, and mouse to
all employees. These remain company property and must be returned upon separation.
Employees working remotely are responsible for maintaining a reliable internet
connection with a minimum speed of 25 Mbps download.

A home office stipend of $50 per month is available to employees who work remotely
more than 3 days per week. To claim this stipend, submit a request via the finance
portal by the 15th of each month.

SECTION 4: PROFESSIONAL DEVELOPMENT
--------------------------------------
Each employee has an annual learning budget of $1,500. This budget may be used for:
  - Online courses (Coursera, Udemy, LinkedIn Learning, etc.)
  - Books and technical publications
  - Conferences and workshops (travel included up to $500)
  - Professional certifications and exam fees

Requests over $200 require manager pre-approval. Reimbursements are processed
within 30 days of submission. The budget does not roll over; unused amounts are
forfeited at the end of the fiscal year (December 31).

SECTION 5: CODE OF CONDUCT
----------------------------
All employees are expected to treat colleagues, clients, and partners with respect
and professionalism. Harassment, discrimination, or bullying of any kind will not
be tolerated and may result in immediate termination.

Any suspected violation of this code should be reported to HR at hr@acme.example.com
or via the anonymous ethics hotline at 1-800-ACME-ETH. All reports are treated
confidentially. Retaliation against anyone who reports in good faith is itself a
violation of this policy.

SECTION 6: EQUIPMENT DAMAGE AND LOSS
--------------------------------------
Accidental damage to company equipment should be reported to IT within 24 hours.
First incidents are covered at no cost to the employee. A second incident within
12 months requires a $100 employee contribution toward repair or replacement.
Theft must be reported to both IT and local law enforcement within 24 hours.

==================================================
Questions? Contact hr@acme.example.com
==================================================
"""

POLICY_FILE = "company_policy.txt"

def create_policy_file():
    """Write the sample policy document to disk."""
    with open(POLICY_FILE, "w") as f:
        f.write(POLICY_DOCUMENT)
    print(f"📄 Created sample policy document: {POLICY_FILE}")
    print(f"   ({len(POLICY_DOCUMENT.split())} words, {len(POLICY_DOCUMENT)} characters)\n")

def read_policy_file() -> str:
    """Read and return the policy document content."""
    with open(POLICY_FILE, "r") as f:
        return f.read()

# ─── Document Q&A System ────────────────────────────────────────────────────

def build_system_prompt(document: str) -> str:
    return f"""You are an HR assistant for ACME Corporation. Your job is to answer employee questions
strictly based on the provided company policy document.

Rules:
1. ONLY answer based on information explicitly stated in the document.
2. If the answer is NOT in the document, respond with exactly:
   "This information is not in the document."
3. Quote or reference the relevant section when answering.
4. Be concise — 2-3 sentences maximum.
5. Never make up or infer information not present in the document.

COMPANY POLICY DOCUMENT:
{document}"""

def ask_document(question: str, document_content: str) -> str:
    """Ask Claude a question grounded in the policy document."""
    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=512,
        system=build_system_prompt(document_content),
        messages=[{"role": "user", "content": question}],
    )
    return message.content[0].text

# ─── Main ───────────────────────────────────────────────────────────────────

print("📋 DOCUMENT Q&A — Company Policy Assistant")
print("=" * 55)

# Step 1: Create the policy document
create_policy_file()

# Step 2: Read it back
try:
    policy_content = read_policy_file()
except FileNotFoundError:
    print("❌ Could not read policy file.")
    sys.exit(1)

print("💡 Sample questions to try:")
print("   - How many PTO days do I get in year 3?")
print("   - What is the home office stipend?")
print("   - Can I use my learning budget for a conference?")
print("   - What is the company's vacation policy for contractors?")
print("   - How do I report harassment?")
print("\nType 'quit' to exit the session.\n")

# Step 3: Q&A loop
total_questions = 0
answered        = 0
not_found       = 0

while True:
    try:
        question = input("❓ Your question: ").strip()
    except (KeyboardInterrupt, EOFError):
        break

    if not question:
        continue

    if question.lower() in ("quit", "exit", "q"):
        break

    total_questions += 1
    print("⏳ Looking up in policy document...")

    try:
        answer = ask_document(question, policy_content)
        print(f"\n🤖 Answer: {answer}\n")

        if "not in the document" in answer.lower():
            not_found += 1
        else:
            answered += 1

    except anthropic.APIError as e:
        print(f"❌ API error: {e}")

# ─── Session Summary ────────────────────────────────────────────────────────
print(f"\n{'=' * 55}")
print(f"📊 SESSION SUMMARY")
print(f"{'=' * 55}")
print(f"  Questions asked     : {total_questions}")
print(f"  Answered from doc   : {answered}")
print(f"  Not in document     : {not_found}")
if total_questions > 0:
    hit_rate = int(answered / total_questions * 100)
    print(f"  Document hit rate   : {hit_rate}%")
print(f"{'=' * 55}")
print("✅ Session complete.")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Document grounding — putting the full text in the system prompt anchors Claude to facts
# ✅ RAG pattern basics — read file → inject into system → answer from it (without vector DB)
# ✅ "Answer only from the document" instruction — dramatically reduces hallucination
# ✅ Tracking hit rate — knowing when Claude couldn't find answers reveals document gaps
#
# 🔗 BUILDS ON: Exercise 191 (system prompt), Exercise 192 (structured prompts)
# 🚀 NEXT: Exercise 199 — The Data Analyst
