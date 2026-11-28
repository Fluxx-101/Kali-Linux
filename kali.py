import os
import platform
import datetime
import time
import subprocess
import sys

def clear_screen():
    # Checks if Windows or Linux/Mac and clears screen accordingly
    os.system('cls' if os.name == 'nt' else 'clear')

def print_boot():
    print("[ OK ] Started System Initialization.")
    time.sleep(0.5)
    print("[ OK ] Started Kernel.")
    time.sleep(0.5)
    print("[ OK ] Started Network Manager.")
    time.sleep(0.5)
    print("[ OK ] Reached target Graphical Interface.")
    time.sleep(0.5)
    print("\nWelcome to Kali Linux Rolling (x86_64)\n")

def run_command(cmd):
    cmd_lower = cmd.lower()
    
    if cmd_lower == 'help':
        print("Available commands: help, clear, whoami, uname, ls, nmap, date, exit")
    elif cmd_lower == 'whoami':
        print("root")
    elif cmd_lower == 'uname -a':
        print(f"Linux kali {platform.release()} {platform.version()} {platform.machine()} GNU/Linux")
    elif cmd_lower == 'date':
        print(datetime.datetime.now().strftime("%A, %B %d, %Y %H:%M:%S"))
    elif cmd_lower == 'ls':
        try:
            files = os.listdir('.')
            for f in files:
                print(f)
        except Exception as e:
            print(str(e))
    elif cmd_lower == 'nmap':
        print("Starting Nmap 7.94 ( https://nmap.org )")
        print("Nmap scan report for target")
        print("Host is up (0.00032s latency).")
        print("PORT   STATE SERVICE")
        print("22/tcp open  ssh")
        print("80/tcp open  http")
    elif cmd_lower == 'exit':
        print("Connection closed.")
        return False
    elif cmd_lower != 'clear':
        # Try to run it as a real system command
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, check=True)
            if result.stdout:
                print(result.stdout)
            if result.stderr:
                print(result.stderr)
        except FileNotFoundError:
            print(f"bash: {cmd}: command not found")
        except Exception as e:
            print(f"Error running command: {e}")
            
    return True

if __name__ == "__main__":
    clear_screen()
    print_boot()
    
    while True:
        try:
            # We use input() which will trigger EOFError if no input is available (like on GitHub)
            cmd = input("\033[1;35mroot@kali\033[0m:\033[1;36m~\033[0m# ")
            if cmd.strip() == '':
                continue
            if cmd.strip().lower() == 'clear':
                clear_screen()
                continue
            
            if not run_command(cmd):
                break
        except EOFError:
            # This happens on GitHub because there is no physical keyboard
            print("\n[INFO] No input stream detected (Expected in headless mode). Exiting gracefully.")
            break
        except KeyboardInterrupt:
            print("\nKeyboard interrupt detected. Exiting...")
            break
