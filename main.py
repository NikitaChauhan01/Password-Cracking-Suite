# ===== IMPORTS =====
import os

from modules.user_input import load_password_samples
from modules.dictionary_generator import generate_dictionary, save_dictionary
from modules.password_strength_analyzer import analyze
from modules.brute_force_simulator import brute_force_simulation
from modules.hash_demo import generate_hash


# ===== BASE DIRECTORY =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ensure required folders exist
os.makedirs(os.path.join(BASE_DIR, "reports"), exist_ok=True)
os.makedirs(os.path.join(BASE_DIR, "wordlists"), exist_ok=True)


# ===== START =====
print("=== Password Cracking Suite Started ===")


# ===== LOAD INPUT =====
passwords = load_password_samples()
print("Passwords loaded:", passwords)


# ===== DICTIONARY GENERATION =====
dictionary = generate_dictionary(passwords)
save_dictionary(dictionary)
print("Dictionary generated and saved!")


# ===== PASSWORD STRENGTH ANALYSIS =====
print("\n=== Password Strength Analysis ===")
for pwd in passwords:
    strength, entropy = analyze(pwd)
    print(f"{pwd} -> {strength} (Entropy: {entropy:.2f})")


# ===== BRUTE FORCE SIMULATION =====
print("\n=== Brute Force Simulation ===")
for pwd in passwords:
    found, attempts, time_taken = brute_force_simulation(pwd)

    if found:
        print(f"{pwd} cracked in {attempts} attempts, time: {time_taken}s")
    else:
        print(f"{pwd} not cracked (attempt limit reached)")


# ===== HASH EXTRACTION DEMO =====
print("\n=== Hash Extraction Demo (SHA-256) ===")
for pwd in passwords:
    hashed = generate_hash(pwd)
    print(f"{pwd} -> {hashed}")


# ===== REPORT GENERATION =====
print("\n=== Generating Final Audit Report ===")

report_path = os.path.join(BASE_DIR, "reports", "audit_report.txt")
with open(report_path, "w") as report:
    report.write("PASSWORD SECURITY AUDIT REPORT\n")
    report.write("==============================\n\n")

    for pwd in passwords:
        strength, entropy = analyze(pwd)
        report.write(f"Password: {pwd}\n")
        report.write(f"Strength: {strength}\n")
        report.write(f"Entropy: {entropy:.2f}\n\n")

    report.write("Recommendations:\n")
    report.write("- Use minimum 12 characters\n")
    report.write("- Avoid dictionary words\n")
    report.write("- Use uppercase, lowercase, numbers & symbols\n")


print("\n=== All Modules Executed Successfully ===")
print("=== Execution Completed ===")
