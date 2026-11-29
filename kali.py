import os
import platform
import datetime
import time
import subprocess
import sys
import socket
import json
import xml.etree.ElementTree as ET

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_boot():
    print("[ * ] Initializing Kali Linux Replica (Penetration Mode)...")
    time.sleep(0.5)
    print("[ + ] Loading PowerShell Core...")
    time.sleep(0.5)
    print("[ + ] Establishing Network Stack...")
    time.sleep(0.5)
    print("[ OK ] Reached target Graphical Interface.")
    time.sleep(0.5)
    print("\nWelcome to Kali Linux Rolling (x86_64)\n")

def winrm_connect(target, username, password):
    """
    Simulates evil-winrm by sending a SOAP request to the WinRM endpoint.
    """
    print(f"[ * ] Connecting to {target} as {username}...")
    
    # WinRM Endpoint URL
    url = f"http://{target}:5985/wsman"
    
    # SOAP Envelope for ExecuteCommand
    soap_envelope = f"""<s:Envelope xmlns:s="http://schemas.xmlsoap.org/soap/envelope/" 
                          xmlns:wmx="http://schemas.microsoft.com/wbem/wsman/1/wsman.xsd" 
                          xmlns:wmi="http://schemas.microsoft.com/wbem/wsman/1/wmi">
    <s:Header>
        <h:Security s:mustUnderstand="true" xmlns:h="http://schemas.dmtf.org/wbem/wsman/1/wsman.xsd" 
                    xmlns="http://schemas.dmtf.org/wbem/wsman/1/wsman.xsd">
            <h:UsernameToken>
                <h:Username>{username}</h3>
                <h:Password>{password}</h3>
            </h:UsernameToken>
        </h:Security>
    </s:Header>
    <s:Body>
        <wmx:ExecuteCommand>
            <wmx:CommandId>1</wmx:CommandId>
            <wmx:CommandLine>systeminfo</wmx:CommandLine>
        </wmx:ExecuteCommand>
    </s:Body>
</s:Envelope>"""

    try:
        # Use PowerShell to send the request
        ps_command = f"""
        $url = '{url}'
        $soap = '''{soap_envelope.replace("'", "''")}'''
        $headers = @{{'Content-Type'='text/xml; charset=utf-8'}}
        $response = Invoke-WebRequest -Uri $url -Method Post -Body $soap -Headers $headers -UseBasicParsing
        Write-Output $response.Content
        """
        
        result = subprocess.run(['powershell', '-Command', ps_command], 
                                capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0:
            print("[ + ] Connection Successful!")
            print(result.stdout[:500]) # Print first 500 chars
            return True
        else:
            print(f"[!] Connection Failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"[!] Error: {e}")
        return False

def run_command(cmd):
    cmd_lower = cmd.lower()

    if cmd_lower == 'help':
        print("Available commands: help, clear, whoami, uname, ls, nmap, date, exit, evil-winrm, ping")
    elif cmd_lower == 'whoami':
        try:
            user = subprocess.check_output(['powershell', '-Command', '$env:USERNAME']).decode().strip()
            print(user)
        except:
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
    elif cmd_lower == 'clear':
        clear_screen()
        return True
    elif cmd_lower == 'nmap':
        print("Starting Nmap 7.94 ( https://nmap.org )")
        ports_to_check = [22, 80, 443, 3389, 5985, 5986]
        for port in ports_to_check:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex(('127.0.0.1', port))
            if result == 0:
                print(f"{port}/tcp open  service")
            else:
                print(f"{port}/tcp closed service")
            sock.close()
    elif cmd_lower == 'evil-winrm':
        print("[ * ] Starting evil-winrm simulation...")
        target = input("[*] Target IP: ")
        username = input("[*] Username: ")
        password = input("[*] Password: ")
        
        if winrm_connect(target, username, password):
            print("[ + ] Session Active. Type 'exit' to leave.")
            while True:
                cmd = input(f"winrm@{target}:# ")
                if cmd.lower() == 'exit':
                    break
                # Execute command on target via WinRM
                print(f"[ * ] Executing: {cmd}")
                # Simplified: just show the command was sent
                print(f"[ + ] Command sent to {target}")
        else:
            print("[ ! ] Could not establish session.")
    elif cmd_lower == 'ping':
        print("Usage: ping <target_ip>")
    elif cmd_lower.startswith('ping '):
        target = cmd.split()[1]
        print(f"Pinging {target} with 32 bytes of data:")
        for i in range(3):
            time.sleep(0.5)
            print(f"Reply from {target}: bytes=32 time={i*10}ms TTL=128")
        print(f"\nPing statistics for {target}:")
        print(f"    Packets: Sent = 3, Received = 3, Lost = 0 (0% loss)")
    elif cmd_lower != 'clear':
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
            cmd = input("\033[1;35mroot@kali\033[0m:\033[1;36m~\033[0m# ")
            if cmd.strip() == '':
                continue
            if cmd.strip().lower() == 'clear':
                clear_screen()
                continue

            if not run_command(cmd):
                break
        except EOFError:
            print("\n[INFO] No input stream detected. Exiting gracefully.")
            break
        except KeyboardInterrupt:
            print("\nKeyboard interrupt detected. Exiting...")
            break
