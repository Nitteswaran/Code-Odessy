# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 166: The File Encryptor
# MODULE: File Hacker | TOPIC: File I/O, XOR Encryption, ord(), chr()
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You need to send sensitive mission briefings across an insecure channel.
# You build a simple XOR cipher — the same mathematical operation that encrypts
# also decrypts. It's not NSA-grade (use cryptography library for that),
# but it perfectly demonstrates how symmetric encryption works at its core.
# Every character becomes a number, gets XOR'd, and transforms back to a character.
#
# 🎯 YOUR MISSION:
# 1) Write xor_encrypt(text, key) using ord() and chr()
# 2) encrypt(message, key) writes the encrypted bytes to a .enc file
# 3) decrypt(filename, key) reads the .enc file and recovers the original text
# 4) Test: encrypt a message, decrypt it, verify it matches the original exactly
# 5) Show that the wrong key produces garbage output
#
# 💡 HINT: ord('A') = 65, chr(65) = 'A'. XOR: 65 ^ 42 = 91, 91 ^ 42 = 65. Magic!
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
#
# ────────────────────────────────────────────────────

# ── STEP 1: XOR encryption function ───────────────────────────────────────────
def xor_encrypt(text, key):
    """
    XOR each character's ASCII value with the key.
    Works for both encryption AND decryption (XOR is its own inverse).
    """
    encrypted_chars = []
    for i, char in enumerate(text):
        char_code = ord(char)            # Convert character → integer (ASCII)
        key_char  = key[i % len(key)]   # Cycle through key if shorter than text
        key_code  = ord(key_char)
        xor_code  = char_code ^ key_code # XOR the two integers
        encrypted_chars.append(chr(xor_code))  # Convert integer → character
    return "".join(encrypted_chars)

# ── STEP 2: Encrypt and write to .enc file ────────────────────────────────────
def encrypt(message, key, filename):
    encrypted = xor_encrypt(message, key)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(encrypted)
    print(f"🔒 Encrypted and saved to '{filename}'")
    print(f"   Original : {message}")
    print(f"   Encrypted: {repr(encrypted)}")  # repr() shows hidden chars
    return encrypted

# ── STEP 3: Decrypt from .enc file ────────────────────────────────────────────
def decrypt(filename, key):
    with open(filename, "r", encoding="utf-8") as f:
        encrypted = f.read()
    decrypted = xor_encrypt(encrypted, key)   # Same function — XOR reverses itself!
    print(f"\n🔓 Decrypted '{filename}':")
    print(f"   Decrypted: {decrypted}")
    return decrypted

# ── STEP 4: Test encrypt → decrypt → verify ───────────────────────────────────
print("═" * 55)
print("🕵️   XOR FILE ENCRYPTOR")
print("═" * 55)

secret_message = "Meet me at the old warehouse at midnight. Bring the code."
correct_key    = "PYTHON42"

encrypted = encrypt(secret_message, correct_key, "mission.enc")

recovered = decrypt("mission.enc", correct_key)

print(f"\n✅ Verification: original == recovered? {secret_message == recovered}")

# ── STEP 5: Wrong key produces garbage ────────────────────────────────────────
wrong_key = "WRONGKEY"
print(f"\n❌ Decrypting with WRONG key '{wrong_key}':")
with open("mission.enc", "r", encoding="utf-8") as f:
    encrypted_text = f.read()

garbage = xor_encrypt(encrypted_text, wrong_key)
print(f"   Result: {repr(garbage)}")
print("   ^ That's unreadable garbage — wrong key produces nonsense!")

# ── BONUS: Show the math step by step ─────────────────────────────────────────
print("\n🔬 XOR Math Demo (first character only):")
c = secret_message[0]        # 'M'
k = correct_key[0]           # 'P'
enc_char = chr(ord(c) ^ ord(k))

print(f"   char '{c}' = ASCII {ord(c)}")
print(f"   key  '{k}' = ASCII {ord(k)}")
print(f"   {ord(c)} XOR {ord(k)} = {ord(c) ^ ord(k)} = '{enc_char}'")
print(f"   {ord(enc_char)} XOR {ord(k)} = {ord(enc_char) ^ ord(k)} = '{chr(ord(enc_char) ^ ord(k))}'")
print(f"   ✅ We got '{c}' back!")

# ── NOTE: Real encryption ──────────────────────────────────────────────────────
print("\n⚠️  For production: use the 'cryptography' library (pip install cryptography)")
print("   from cryptography.fernet import Fernet  # AES-128 encryption")
print("   XOR is educational — it's easily cracked with frequency analysis!")
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ ord() and chr() — convert between characters and their ASCII/Unicode integers
# ✅ XOR (^) operator — the bitwise exclusive OR; its own inverse operation
# ✅ Key cycling — i % len(key) repeats the key to match any message length
# ✅ repr() — shows hidden/unprintable characters as escape sequences like \x1f
# ✅ Symmetric encryption concept — same key/operation both encrypts and decrypts

# 🔗 BUILDS ON: Exercise 161-165 — File reading and writing patterns
# 🚀 NEXT: Exercise 167 — The Word Counter
