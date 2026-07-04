#!/usr/bin/env python3

import sys
import argparse



def caesar_encrypt(text: str, shift: int) -> str:
    """
    Encrypt plaintext using a Caesar (shift) cipher.

    Formula: E_n(x) = (x + n) mod 26

    Only alphabetic characters are shifted. Case is preserved.
    Spaces, digits, and punctuation pass through unchanged.
    """
    result = []
    for char in text:
        if char.isupper():
            shifted = (ord(char) - ord('A') + shift) % 26
            result.append(chr(shifted + ord('A')))
        elif char.islower():
            shifted = (ord(char) - ord('a') + shift) % 26
            result.append(chr(shifted + ord('a')))
        else:
            result.append(char)
    return ''.join(result)


def caesar_decrypt(text: str, shift: int) -> str:
    """
    Decrypt ciphertext using a Caesar (shift) cipher.

    Formula: D_n(x) = (x - n) mod 26

    Symmetric operation: decrypting is encrypting with the negative shift.
    """
    return caesar_encrypt(text, -shift)


def get_valid_shift() -> int:
    """Prompt the user for a shift key and validate the input."""
    while True:
        raw = input("Enter shift key (1-25): ").strip()
        try:
            shift = int(raw)
        except ValueError:
            print("  ❌ Please enter a whole number.")
            continue
        if not (1 <= shift <= 25):
            print("  ❌ Shift must be between 1 and 25.")
            continue
        return shift


def run_cli_interactive():
    """Interactive menu-driven CLI."""
    print("=" * 55)
    print("        CAESAR CIPHER — DecodeLabs Project 2")
    print("=" * 55)
    print("Encrypt and decrypt text using a shift cipher.")
    print("Non-letter characters (spaces, numbers, punctuation)")
    print("are preserved exactly as entered.\n")

    while True:
        print("\nChoose an option:")
        print("  1. Encrypt text")
        print("  2. Decrypt text")
        print("  3. Encrypt + show decrypted verification")
        print("  4. Exit")
        choice = input("Your choice (1-4): ").strip()

        if choice == '1':
            text = input("Enter text to encrypt: ")
            shift = get_valid_shift()
            encrypted = caesar_encrypt(text, shift)
            print(f"\n  Plaintext : {text}")
            print(f"  Shift Key : {shift}")
            print(f"  Ciphertext: {encrypted}")

        elif choice == '2':
            text = input("Enter text to decrypt: ")
            shift = get_valid_shift()
            decrypted = caesar_decrypt(text, shift)
            print(f"\n  Ciphertext: {text}")
            print(f"  Shift Key : {shift}")
            print(f"  Plaintext : {decrypted}")

        elif choice == '3':
            text = input("Enter text to encrypt: ")
            shift = get_valid_shift()
            encrypted = caesar_encrypt(text, shift)
            decrypted = caesar_decrypt(encrypted, shift)
            print(f"\n  Original  : {text}")
            print(f"  Encrypted : {encrypted}")
            print(f"  Decrypted : {decrypted}")
            match = "✅ MATCH" if decrypted == text else "❌ MISMATCH"
            print(f"  Verification: {match}")

        elif choice == '4':
            print("\nGoodbye! 🔐")
            sys.exit(0)

        else:
            print("  ❌ Invalid choice. Please select 1-4.")


def run_cli_oneshot(args):
    """Non-interactive single-run CLI, driven by argparse flags."""
    if args.shift is None or not (1 <= args.shift <= 25):
        print("❌ Error: --shift must be provided and be between 1 and 25.")
        sys.exit(1)
    if not args.text:
        print("❌ Error: --text is required in one-shot mode.")
        sys.exit(1)

    if args.encrypt:
        result = caesar_encrypt(args.text, args.shift)
        print(f"Plaintext : {args.text}")
        print(f"Shift Key : {args.shift}")
        print(f"Ciphertext: {result}")
    elif args.decrypt:
        result = caesar_decrypt(args.text, args.shift)
        print(f"Ciphertext: {args.text}")
        print(f"Shift Key : {args.shift}")
        print(f"Plaintext : {result}")


# ---------------------------------------------------------------------------
# GUI mode (Tkinter)
# ---------------------------------------------------------------------------

def run_gui():
    import tkinter as tk
    from tkinter import ttk, messagebox

    class CaesarCipherApp:
        def __init__(self, root):
            self.root = root
            self.root.title("Caesar Cipher Tool — DecodeLabs Project 2")
            self.root.geometry("620x560")
            self.root.resizable(False, False)
            self.root.configure(bg="#1b2430")

            self._build_styles()
            self._build_ui()

        # ---------- UI construction ----------

        def _build_styles(self):
            style = ttk.Style(self.root)
            style.theme_use("clam")

            style.configure("TFrame", background="#1b2430")
            style.configure(
                "Header.TLabel",
                background="#1b2430",
                foreground="#eaf2ff",
                font=("Segoe UI", 18, "bold"),
            )
            style.configure(
                "Sub.TLabel",
                background="#1b2430",
                foreground="#93a4bd",
                font=("Segoe UI", 10),
            )
            style.configure(
                "Field.TLabel",
                background="#1b2430",
                foreground="#cbd5e6",
                font=("Segoe UI", 10, "bold"),
            )
            style.configure("Encrypt.TButton", font=("Segoe UI", 10, "bold"), padding=8)
            style.configure("Decrypt.TButton", font=("Segoe UI", 10, "bold"), padding=8)
            style.configure("TSpinbox", padding=4)

        def _build_ui(self):
            container = ttk.Frame(self.root, padding=24)
            container.pack(fill="both", expand=True)

            ttk.Label(container, text="🔐 Caesar Cipher Tool", style="Header.TLabel").pack(anchor="w")
            ttk.Label(
                container,
                text="Shift-based encryption & decryption — DecodeLabs Project 2",
                style="Sub.TLabel",
            ).pack(anchor="w", pady=(0, 16))

            # Input text
            ttk.Label(container, text="Input Text", style="Field.TLabel").pack(anchor="w")
            self.input_text = tk.Text(
                container, height=5, font=("Consolas", 11),
                bg="#0f1620", fg="#eaf2ff", insertbackground="#eaf2ff",
                relief="flat", padx=8, pady=8, wrap="word"
            )
            self.input_text.pack(fill="x", pady=(4, 12))

            # Shift key row
            shift_row = ttk.Frame(container)
            shift_row.pack(fill="x", pady=(0, 12))
            ttk.Label(shift_row, text="Shift Key (1–25):", style="Field.TLabel").pack(side="left")
            self.shift_var = tk.IntVar(value=3)
            self.shift_spin = ttk.Spinbox(
                shift_row, from_=1, to=25, textvariable=self.shift_var, width=6, justify="center"
            )
            self.shift_spin.pack(side="left", padx=(10, 0))

            # Buttons
            btn_row = ttk.Frame(container)
            btn_row.pack(fill="x", pady=(0, 12))
            ttk.Button(
                btn_row, text="Encrypt ➜", style="Encrypt.TButton", command=self.on_encrypt
            ).pack(side="left", expand=True, fill="x", padx=(0, 6))
            ttk.Button(
                btn_row, text="Decrypt ➜", style="Decrypt.TButton", command=self.on_decrypt
            ).pack(side="left", expand=True, fill="x", padx=(6, 0))

            # Output text
            ttk.Label(container, text="Output", style="Field.TLabel").pack(anchor="w")
            self.output_text = tk.Text(
                container, height=5, font=("Consolas", 11),
                bg="#0f1620", fg="#7CFFB2", insertbackground="#eaf2ff",
                relief="flat", padx=8, pady=8, wrap="word"
            )
            self.output_text.pack(fill="x", pady=(4, 12))
            self.output_text.config(state="disabled")

            # Utility buttons
            util_row = ttk.Frame(container)
            util_row.pack(fill="x", pady=(0, 8))
            ttk.Button(util_row, text="Copy Output", command=self.copy_output).pack(side="left")
            ttk.Button(util_row, text="Clear All", command=self.clear_all).pack(side="left", padx=(8, 0))
            ttk.Button(util_row, text="Verify Round-Trip", command=self.verify_roundtrip).pack(side="left", padx=(8, 0))

            self.status_var = tk.StringVar(value="Ready.")
            ttk.Label(container, textvariable=self.status_var, style="Sub.TLabel").pack(anchor="w", pady=(8, 0))

        # ---------- Actions ----------

        def _get_shift(self):
            try:
                shift = int(self.shift_var.get())
            except (tk.TclError, ValueError):
                messagebox.showerror("Invalid Shift", "Shift key must be a whole number.")
                return None
            if not (1 <= shift <= 25):
                messagebox.showerror("Invalid Shift", "Shift key must be between 1 and 25.")
                return None
            return shift

        def _set_output(self, value: str):
            self.output_text.config(state="normal")
            self.output_text.delete("1.0", "end")
            self.output_text.insert("1.0", value)
            self.output_text.config(state="disabled")

        def on_encrypt(self):
            shift = self._get_shift()
            if shift is None:
                return
            text = self.input_text.get("1.0", "end-1c")
            if not text:
                self.status_var.set("Enter some text first.")
                return
            result = caesar_encrypt(text, shift)
            self._set_output(result)
            self.status_var.set(f"Encrypted with shift {shift}.")

        def on_decrypt(self):
            shift = self._get_shift()
            if shift is None:
                return
            text = self.input_text.get("1.0", "end-1c")
            if not text:
                self.status_var.set("Enter some text first.")
                return
            result = caesar_decrypt(text, shift)
            self._set_output(result)
            self.status_var.set(f"Decrypted with shift {shift}.")

        def verify_roundtrip(self):
            shift = self._get_shift()
            if shift is None:
                return
            text = self.input_text.get("1.0", "end-1c")
            if not text:
                self.status_var.set("Enter some text first.")
                return
            encrypted = caesar_encrypt(text, shift)
            decrypted = caesar_decrypt(encrypted, shift)
            self._set_output(f"Encrypted: {encrypted}\nDecrypted: {decrypted}")
            if decrypted == text:
                self.status_var.set("✅ Round-trip verified — decrypted text matches original.")
            else:
                self.status_var.set("❌ Round-trip mismatch — check logic.")

        def copy_output(self):
            value = self.output_text.get("1.0", "end-1c")
            if not value:
                self.status_var.set("Nothing to copy.")
                return
            self.root.clipboard_clear()
            self.root.clipboard_append(value)
            self.status_var.set("Output copied to clipboard.")

        def clear_all(self):
            self.input_text.delete("1.0", "end")
            self._set_output("")
            self.status_var.set("Cleared.")

    root = tk.Tk()
    CaesarCipherApp(root)
    root.mainloop()


# ---------------------------------------------------------------------------
# Entry point / argparse
# ---------------------------------------------------------------------------

def build_arg_parser():
    parser = argparse.ArgumentParser(
        description="Caesar Cipher Tool — DecodeLabs Project 2 (CLI + GUI merged)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python3 caesar_cipher.py                       # launch GUI (default)\n"
            "  python3 caesar_cipher.py --gui                 # launch GUI explicitly\n"
            "  python3 caesar_cipher.py --cli                 # interactive CLI menu\n"
            "  python3 caesar_cipher.py --cli -e -t \"Attack at Dawn\" -s 5\n"
            "  python3 caesar_cipher.py --cli -d -t \"Fyyfhp fy Ifbs\" -s 5\n"
        ),
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--gui", action="store_true", help="Launch the Tkinter GUI (default mode)")
    mode.add_argument("--cli", action="store_true", help="Launch the command-line interface")

    action = parser.add_mutually_exclusive_group()
    action.add_argument("-e", "--encrypt", action="store_true", help="One-shot encrypt (requires --cli, -t, -s)")
    action.add_argument("-d", "--decrypt", action="store_true", help="One-shot decrypt (requires --cli, -t, -s)")

    parser.add_argument("-t", "--text", type=str, help="Text to encrypt/decrypt (one-shot CLI mode)")
    parser.add_argument("-s", "--shift", type=int, help="Shift key, 1-25 (one-shot CLI mode)")

    return parser


def main():
    parser = build_arg_parser()
    args = parser.parse_args()

    if args.cli:
        if args.encrypt or args.decrypt:
            run_cli_oneshot(args)
        else:
            run_cli_interactive()
    else:
        # Default to GUI if --cli was not specified (covers --gui and no flags at all)
        run_gui()


if __name__ == "__main__":
    main()