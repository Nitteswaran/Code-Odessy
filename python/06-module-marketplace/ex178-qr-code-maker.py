# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 178: The QR Code Maker
# MODULE: Module Marketplace | TOPIC: qrcode library, PIL
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your event management app needs to generate QR codes for tickets,
# payment links, and digital business cards. The `qrcode` library
# wraps the full QR standard into a Pythonic API, and Pillow lets
# you customise colours and sizes to match your brand.
#
# 🎯 YOUR MISSION:
# 1) pip install qrcode[pil]  (shown as a comment)
# 2) Basic: qr = qrcode.make("https://example.com"); qr.save("basic.png")
# 3) Custom: qrcode.QRCode with error_correction, box_size, border
# 4) Coloured QR: use fill_color and back_color on make_image()
# 5) Batch: list of (label, url) pairs → saved files
# 6) try/except ImportError to handle missing library gracefully
#
# 💡 HINT: ERROR_CORRECT_H allows ~30% of the code to be damaged and still scan.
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
import os
import sys

# pip install qrcode[pil]

try:
    import qrcode
    from qrcode.constants import ERROR_CORRECT_L, ERROR_CORRECT_M, ERROR_CORRECT_H

    # ── Output directory ──────────────────────────────
    OUT_DIR = "/tmp/qrcodes"
    os.makedirs(OUT_DIR, exist_ok=True)

    # ── 2: Basic QR code ─────────────────────────────
    print("=== 2: Basic QR Code ===")
    basic_qr = qrcode.make("https://example.com")
    basic_path = os.path.join(OUT_DIR, "basic.png")
    basic_qr.save(basic_path)
    print(f"Saved: {basic_path}")


    # ── 3: Custom QRCode object ───────────────────────
    print("\n=== 3: Custom QR Code ===")
    def make_custom_qr(data, filename, error_correction=ERROR_CORRECT_H,
                       box_size=10, border=4,
                       fill_color="black", back_color="white"):
        """
        Create a customised QR code and save it.

        error_correction levels:
            ERROR_CORRECT_L  ~7% correction
            ERROR_CORRECT_M  ~15% correction
            ERROR_CORRECT_H  ~30% correction (best for printed codes)
        """
        qr = qrcode.QRCode(
            version=None,               # auto-select size
            error_correction=error_correction,
            box_size=box_size,          # pixels per module (box)
            border=border,              # quiet zone width in boxes
        )
        qr.add_data(data)
        qr.make(fit=True)              # auto-scale version

        img = qr.make_image(fill_color=fill_color, back_color=back_color)
        path = os.path.join(OUT_DIR, filename)
        img.save(path)
        print(f"Saved: {path}  ({img.size[0]}×{img.size[1]} px)")
        return path

    make_custom_qr(
        "https://python.org",
        "python-org.png",
        error_correction=ERROR_CORRECT_H,
        box_size=12,
        border=6,
    )


    # ── 4: Coloured QR codes ──────────────────────────
    print("\n=== 4: Coloured QR Codes ===")
    colour_combos = [
        ("darkblue",  "lightyellow", "blue-on-yellow.png"),
        ("darkgreen", "white",       "green-on-white.png"),
        ("purple",    "lavender",    "purple-on-lavender.png"),
    ]

    for fill, back, fname in colour_combos:
        make_custom_qr(
            f"QR Demo — fill={fill} back={back}",
            fname,
            fill_color=fill,
            back_color=back,
            box_size=8,
        )


    # ── 5: Batch generation ───────────────────────────
    print("\n=== 5: Batch QR Generation ===")
    batch_items = [
        ("ticket_001",  "https://events.example.com/ticket/001"),
        ("ticket_002",  "https://events.example.com/ticket/002"),
        ("payment_link","https://pay.example.com/invoice/INV-4421"),
        ("vcard_alice", "BEGIN:VCARD\nVERSION:3.0\nFN:Alice Smith\nEND:VCARD"),
    ]

    saved_files = []
    for label, data in batch_items:
        path = make_custom_qr(
            data,
            f"{label}.png",
            error_correction=ERROR_CORRECT_M,
            box_size=8,
            border=4,
        )
        saved_files.append(path)

    print(f"\nBatch complete: {len(saved_files)} QR codes saved to {OUT_DIR}/")

    # ── List generated files ──────────────────────────
    print("\n=== Generated Files ===")
    for fname in sorted(os.listdir(OUT_DIR)):
        fpath = os.path.join(OUT_DIR, fname)
        size  = os.path.getsize(fpath)
        print(f"  {fname:<30} {size:>7,} bytes")

except ImportError:
    # ── Graceful fallback ─────────────────────────────
    print("qrcode is not installed.")
    print("Install it with:  pip install qrcode[pil]")
    print()
    print("Here is what the code would produce:")
    print()
    print("  import qrcode")
    print()
    print("  # Basic — one-liner")
    print("  img = qrcode.make('https://example.com')")
    print("  img.save('basic.png')")
    print()
    print("  # Custom — control size, error correction, and colour")
    print("  qr = qrcode.QRCode(")
    print("      version=None,                              # auto-size")
    print("      error_correction=qrcode.ERROR_CORRECT_H,  # 30% recovery")
    print("      box_size=10,                               # px per module")
    print("      border=4,                                  # quiet zone")
    print("  )")
    print("  qr.add_data('https://python.org')")
    print("  qr.make(fit=True)")
    print("  img = qr.make_image(fill_color='darkblue', back_color='white')")
    print("  img.save('colored.png')")
    print()
    print("  # Batch generation")
    print("  for label, url in items:")
    print("      qr = qrcode.make(url)")
    print("      qr.save(f'{label}.png')")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ qrcode.make() — one-liner QR generation; returns a PIL Image object
# ✅ QRCode class — fine-grained control: version, error_correction, box_size
# ✅ error_correction — higher level sacrifices density for damage resilience
# ✅ make_image(fill_color, back_color) — colour customisation via Pillow
# ✅ try/except ImportError — graceful degradation when optional libs are absent
#
# 🔗 BUILDS ON: Exercise 177 — External library patterns and install instructions
# 🚀 NEXT: Exercise 179 — The UUID Generator
