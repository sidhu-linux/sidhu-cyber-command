#!/usr/bin/env python3
import os, random, re, shutil, subprocess, time
from datetime import datetime

G="\033[92m"; C="\033[96m"; Y="\033[93m"; R="\033[91m"; X="\033[0m"; B="\033[1m"
MAX_SECONDS = 60

OPS = {
 "1": ("Wi-Fi Hacking", ["Reviewing wireless encryption standards", "Checking sample access-point settings", "Preparing Wi-Fi security checklist"]),
 "2": ("Password Hacking", ["Evaluating sample password complexity", "Estimating password entropy", "Reviewing authentication policy"]),
 "3": ("Server Access", ["Reviewing server hardening checklist", "Checking sample authentication logs", "Preparing server-security report"]),
 "4": ("Cryptocurrency Mining", ["Generating simulated hashes", "Updating virtual hash-rate counter", "Processing fictional blockchain data"]),
 "5": ("Network Scanning", ["Generating sample host inventory", "Classifying private address ranges", "Preparing network-audit report"]),
 "6": ("Port Scanning", ["Classifying sample port states", "Reviewing common service ports", "Preparing port-audit report"]),
 "7": ("Firewall Bypass", ["Reviewing firewall policy examples", "Evaluating sample allow/deny rules", "Preparing firewall report"]),
 "8": ("Database Hacking", ["Reviewing database access-control examples", "Checking sample role permissions", "Preparing database report"]),
 "9": ("IP Tracking", ["Classifying documentation IP ranges", "Reviewing subnet information", "Preparing IP-intelligence report"]),
 "10": ("Packet Sniffing", ["Parsing fictional packet headers", "Classifying sample TCP and UDP records", "Preparing packet-analysis report"]),
 "11": ("Phishing Attack", ["Inspecting sample phishing indicators", "Reviewing sender-verification practices", "Preparing awareness report"]),
 "12": ("Encryption Attack", ["Generating a demonstration hash", "Processing sample plaintext", "Reviewing encryption concepts"]),
 "13": ("Vulnerability Scanning", ["Reviewing defensive assessment checklist", "Classifying fictional findings", "Preparing vulnerability report"]),
 "14": ("Digital Forensics", ["Reviewing sample file metadata", "Calculating demonstration file hash", "Inspecting fictional event records"]),
 "15": ("Remote Access", ["Reviewing remote-access policy", "Checking MFA guidance", "Inspecting sample session logs"]),
 "16": ("Complete Security Assessment", ["Starting combined security checklist", "Reviewing sample network configuration", "Preparing combined assessment report"])
}

def hexdata(n=32):
    return "".join(random.choices("0123456789ABCDEF", k=n))

def phone_input():
    while True:
        raw = input(C+"Target phone number (include country code, e.g. +91...): "+X).strip()
        number = re.sub(r"[ \-()]", "", raw)
        if re.fullmatch(r"\+?[1-9]\d{7,14}", number):
            return number
        print(R+"Invalid number format."+X)

def banner():
    os.system("clear")
    print(G+B+r"""
  ███████╗██╗██████╗ ██╗  ██╗██╗   ██╗
  ██╔════╝██║██╔══██╗██║  ██║██║   ██║
  ███████╗██║██║  ██║███████║██║   ██║
  ╚════██║██║██║  ██║██╔══██║██║   ██║
  ███████║██║██████╔╝██║  ██║██║   ██║
  ╚══════╝╚═╝╚═════╝ ╚═╝  ╚═╝╚══════╝
"""+X)
    print(C+B+"       SIDHU CYBER COMMAND"+X)
    print(G+"       TERMUX SIMULATION EDITION"+X)
    print("-"*52)

def send_sms(number, operation):
    message = (f"SIDHU CYBER COMMAND: A {operation} simulation was run using "
               "this number as a reference. This was only a simulation; no "
               "device was accessed, scanned, or compromised.")
    sender = shutil.which("termux-sms-send")
    print(C+"[SMS] Sending clearly labelled simulation notification..."+X)
    if not sender:
        print(R+"[SMS ERROR] termux-sms-send not found. Install Termux:API."+X)
        return
    try:
        result = subprocess.run([sender, "-n", number, message],
                                capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            print(G+"[SMS] Notification submitted to Android SMS service."+X)
        else:
            print(R+"[SMS ERROR] "+(result.stderr or result.stdout or "Unknown error")[:250]+X)
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(R+f"[SMS ERROR] {exc}"+X)

def run_operation(key, number):
    name, activities = OPS[key]
    print(G+B+f"\n[+] INITIALIZING: {name}"+X)
    print(C+"[+] MODE: VISUAL SIMULATION ONLY"+X)
    print(Y+"No target device, network, server, or account is accessed."+X)
    start = time.monotonic()
    previous = None
    try:
        while time.monotonic()-start < MAX_SECONDS:
            activity = random.choice(activities)
            while activity == previous and len(activities)>1:
                activity = random.choice(activities)
            previous = activity
            elapsed = min(int(time.monotonic()-start), MAX_SECONDS)
            bar = "█"*(elapsed*24//MAX_SECONDS)+"░"*(24-elapsed*24//MAX_SECONDS)
            print(f"{G}[{datetime.now():%H:%M:%S}] {activity}..."+X)
            print(C+"[DATA] "+hexdata(32)+X)
            print(Y+f"[STREAM] {random.choice(['TCP','UDP','TLS','DNS'])} | SAMPLE-IP:192.0.2.{random.randint(1,254)} | ID:{hexdata(6)}"+X)
            print(C+f"[{bar}] {elapsed:02d}/{MAX_SECONDS}s\n"+X)
            time.sleep(random.uniform(.35,.75))
    except KeyboardInterrupt:
        print(Y+"\n[!] Operation stopped early."+X)
    print(G+"\n[+] SIMULATION FINISHED"+X)
    send_sms(number, name)

def main():
    while True:
        banner()
        print(Y+"Visual simulations only. The SMS clearly identifies the activity as a simulation."+X)
        number = phone_input()
        while True:
            banner()
            print(C+f"SMS recipient: {number}"+X+"\n")
            for key,(name,_) in OPS.items():
                print(f"{G}[{key:>2}]{X} {name}")
            print(R+"\n[0] Exit"+X)
            choice = input(G+"\nSIDHU@CYBER:~$ "+X).strip()
            if choice == "0":
                return
            if choice not in OPS:
                print(R+"Invalid selection."+X); time.sleep(1); continue
            run_operation(choice, number)
            input(C+"\nPress ENTER for the next operation..."+X)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(R+"\nTerminal closed."+X)
