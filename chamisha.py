
import shutil
import subprocess
import ipaddress
import socket
import os
import getpass


TOOLS = [
    "dmitry",
    "nmap",
    "wireshark",
    "nikto",
    "cryptcat"
]


def show_banner():
    print("=" * 45)
    print("              CHAMISHA")
    print("     Unified Cybersecurity Toolkit")
    print("             Version 0.9")
    print("=" * 45)


def check_dependencies():
    print("\n[*] Checking dependencies...\n")

    for tool in TOOLS:
        path = shutil.which(tool)

        if path:
            print(f"[+] {tool}: Available")
            print(f"    Path: {path}")
        else:
            print(f"[-] {tool}: Not found")


def run_tool(tool, arguments):
    path = shutil.which(tool)

    if not path:
        print(f"[-] {tool} is not available")
        return

    command = [path] + arguments

    print(f"\n[*] Starting {tool}...\n")

    try:
        result = subprocess.run(command, shell=False)
        print(f"\n[*] Exit code: {result.returncode}")

    except OSError as error:
        print(f"[-] Error: {error}")

    except KeyboardInterrupt:
        print("\n[!] Operation cancelled")


def validate_ip(target):
    try:
        ipaddress.IPv4Address(target)
        return True

    except ValueError:
        return False


def validate_port(port):
    return (
        port.isascii()
        and port.isdigit()
        and len(port) <= 5
        and 1 <= int(port) <= 65535
    )


def dmitry_menu():
    while True:
        print("\n===== DMITRY MODULE =====")
        print("[1] IP WHOIS Lookup")
        print("[2] Domain WHOIS Lookup")
        print("[3] Local TCP Port Scan")
        print("[4] Help")
        print("[0] Back to Main Menu")

        choice = input("\nchamisha/dmitry > ").strip()

        if choice == "1":
            target = input("Enter IP address: ").strip()

            if validate_ip(target):
                run_tool("dmitry", ["-i", target])
            else:
                print("[-] Invalid IP address")

        elif choice == "2":
            target = input("Enter domain: ").strip()

            if target and not target.startswith("-"):
                run_tool("dmitry", ["-w", target])
            else:
                print("[-] Invalid target")

        elif choice == "3":
            run_tool("dmitry", ["-p", "127.0.0.1"])

        elif choice == "4":
            run_tool("dmitry", [])

        elif choice == "0":
            break

        else:
            print("[-] Invalid option")


def nmap_menu():
    target = "127.0.0.1"

    while True:
        print("\n===== NMAP MODULE =====")
        print(f"Current Target: {target}")
        print("[1] Host Discovery")
        print("[2] TCP Port Scan")
        print("[3] Service Version Detection")
        print("[4] Specific Port Scan")
        print("[5] Help")
        print("[6] Change Target")
        print("[0] Back to Main Menu")

        choice = input("\nchamisha/nmap > ").strip()

        if choice == "1":
            run_tool("nmap", ["-sn", target])

        elif choice == "2":
            run_tool("nmap", ["-sT", target])

        elif choice == "3":
            run_tool("nmap", ["-sT", "-sV", target])

        elif choice == "4":
            port = input("Enter port number: ").strip()

            if validate_port(port):
                run_tool("nmap", ["-sT", "-p", port, target])
            else:
                print("[-] Invalid port")

        elif choice == "5":
            run_tool("nmap", ["--help"])

        elif choice == "6":
            new_target = input("Enter new IP address: ").strip()

            if validate_ip(new_target):
                print("[!] Only scan authorized systems.")
                confirm = input(
                    "Do you have permission? (y/n): "
                ).strip().lower()

                if confirm == "y":
                    target = new_target
                    print(f"[+] Target changed to {target}")
                else:
                    print("[!] Target change cancelled")
            else:
                print("[-] Invalid IP address")

        elif choice == "0":
            break

        else:
            print("[-] Invalid option")


def get_interfaces():
    return [name for index, name in socket.if_nameindex()]


def wireshark_menu():
    interface = "lo"

    while True:
        print("\n===== WIRESHARK MODULE =====")
        print(f"Current Interface: {interface}")
        print("[1] Launch Wireshark")
        print("[2] List Network Interfaces")
        print("[3] Start Live Capture")
        print("[4] Change Interface")
        print("[5] Open Capture File")
        print("[6] Help")
        print("[0] Back to Main Menu")

        choice = input("\nchamisha/wireshark > ").strip()

        if choice == "1":
            run_tool("wireshark", [])

        elif choice == "2":
            run_tool("wireshark", ["-D"])

        elif choice == "3":
            print("[!] Capture only authorized network traffic.")
            confirm = input("Continue? (y/n): ").strip().lower()

            if confirm == "y":
                run_tool("wireshark", ["-i", interface, "-k", "-p"])
            else:
                print("[!] Capture cancelled")

        elif choice == "4":
            interfaces = get_interfaces()

            print("\nAvailable interfaces:")

            for name in interfaces:
                print(f" - {name}")

            new_interface = input("Enter interface name: ").strip()

            if new_interface in interfaces:
                interface = new_interface
                print(f"[+] Interface changed to {interface}")
            else:
                print("[-] Invalid interface")

        elif choice == "5":
            file_path = input("Enter capture file path: ").strip()
            file_path = os.path.abspath(os.path.expanduser(file_path))

            if os.path.isfile(file_path):
                run_tool("wireshark", ["-r", file_path])
            else:
                print("[-] File not found")

        elif choice == "6":
            run_tool("wireshark", ["--help"])

        elif choice == "0":
            break

        else:
            print("[-] Invalid option")


def nikto_menu():
    target = "127.0.0.1"
    port = "8000"

    while True:
        print("\n===== NIKTO MODULE =====")
        print(f"Current Target: {target}")
        print(f"Current Port: {port}")
        print("[1] Basic Web Scan")
        print("[2] SSL Scan")
        print("[3] Change Target")
        print("[4] Change Port")
        print("[5] Help")
        print("[0] Back to Main Menu")

        choice = input("\nchamisha/nikto > ").strip()

        if choice == "1":
            run_tool("nikto", ["-h", target, "-p", port, "-nossl"])

        elif choice == "2":
            run_tool("nikto", ["-h", target, "-p", port, "-ssl"])

        elif choice == "3":
            new_target = input("Enter new IP address: ").strip()

            if validate_ip(new_target):
                print("[!] Only scan authorized systems.")
                confirm = input(
                    "Do you have permission? (y/n): "
                ).strip().lower()

                if confirm == "y":
                    target = new_target
                    print(f"[+] Target changed to {target}")
                else:
                    print("[!] Target change cancelled")
            else:
                print("[-] Invalid IP address")

        elif choice == "4":
            new_port = input("Enter new port: ").strip()

            if validate_port(new_port):
                port = new_port
                print(f"[+] Port changed to {port}")
            else:
                print("[-] Invalid port")

        elif choice == "5":
            run_tool("nikto", ["-Help"])

        elif choice == "0":
            break

        else:
            print("[-] Invalid option")


def cryptcat_menu():
    target = "127.0.0.1"
    port = "4444"
    key = ""

    while True:
        print("\n===== CRYPTCAT MODULE =====")
        print(f"Current Target: {target}")
        print(f"Current Port: {port}")

        if key:
            print("Encryption Key: ********")
        else:
            print("Encryption Key: Not set")

        print("[1] Start Listener")
        print("[2] Connect to Host")
        print("[3] Change Target")
        print("[4] Change Port")
        print("[5] Set Encryption Key")
        print("[6] Help")
        print("[0] Back to Main Menu")

        choice = input("\nchamisha/cryptcat > ").strip()

        if choice == "1":
            if not key:
                print("[-] Set an encryption key first")
                continue

            print(f"[*] Listening on 127.0.0.1:{port}")
            print("[*] Press Ctrl+C to stop")

            run_tool(
                "cryptcat",
                ["-k", key, "-l", "-s", "127.0.0.1", "-p", port]
            )

        elif choice == "2":
            if not key:
                print("[-] Set an encryption key first")
                continue

            print(f"[*] Connecting to {target}:{port}")
            print("[*] Press Ctrl+C to disconnect")

            run_tool(
                "cryptcat",
                ["-k", key, target, port]
            )

        elif choice == "3":
            new_target = input("Enter new IP address: ").strip()

            if validate_ip(new_target):
                print("[!] Connect only to authorized hosts.")
                confirm = input(
                    "Do you have permission? (y/n): "
                ).strip().lower()

                if confirm == "y":
                    target = new_target
                    print(f"[+] Target changed to {target}")
                else:
                    print("[!] Target change cancelled")
            else:
                print("[-] Invalid IP address")

        elif choice == "4":
            new_port = input("Enter new port: ").strip()

            if validate_port(new_port):
                port = new_port
                print(f"[+] Port changed to {port}")
            else:
                print("[-] Invalid port")

        elif choice == "5":
            new_key = getpass.getpass("Enter encryption key: ")

            if new_key.strip():
                confirm_key = getpass.getpass("Confirm encryption key: ")

                if new_key == confirm_key:
                    key = new_key
                    print("[+] Encryption key updated")
                else:
                    print("[-] Keys do not match")
            else:
                print("[-] Encryption key cannot be empty")

        elif choice == "6":
            run_tool("cryptcat", ["-h"])

        elif choice == "0":
            break

        else:
            print("[-] Invalid option")


def show_menu():
    print("\n[1] DMitry")
    print("[2] Nmap")
    print("[3] Wireshark")
    print("[4] Nikto")
    print("[5] Cryptcat")
    print("[6] Check dependencies")
    print("[0] Exit")


def main():
    show_banner()
    check_dependencies()

    while True:
        show_menu()

        choice = input("\nchamisha > ").strip()

        if choice == "1":
            dmitry_menu()

        elif choice == "2":
            nmap_menu()

        elif choice == "3":
            wireshark_menu()

        elif choice == "4":
            nikto_menu()

        elif choice == "5":
            cryptcat_menu()

        elif choice == "6":
            check_dependencies()

        elif choice == "0":
            print("[+] Goodbye!")
            break

        else:
            print("[-] Invalid option")


if __name__ == "__main__":
    main()
