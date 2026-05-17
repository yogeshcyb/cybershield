import os
import time
import subprocess
import ctypes
WATCH_FILE = r"C:\name\name\OneDrive\Documents\Desktop\PRIVATE_VAULT\Passwords_2026.docx"
INTERFACE_NAME = "Wi-Fi" 
# ---------------------

def trigger_lockdown():
    print("🚨 INTRUSION DETECTED! ISOLATING SYSTEM...")
    
    subprocess.run(f'netsh interface set interface "{INTERFACE_NAME}" admin=disabled', shell=True)
    
    ctypes.windll.user32.MessageBoxW(0, "SECURITY BREACH: System isolated to prevent data theft.", "GuardianWatch AI", 0x10)

def monitor_trap():
    if not os.path.exists(WATCH_FILE):
        print(f"❌ Error: Cannot find {WATCH_FILE}")
        return

    
    last_stat = os.stat(WATCH_FILE).st_mtime
    print(f"🛡️ Shield Active. Monitoring {WATCH_FILE}...")

    while True:
        try:
           
            os.rename(WATCH_FILE, WATCH_FILE)
            
            
            current_stat = os.stat(WATCH_FILE).st_mtime
            if current_stat != last_stat:
                trigger_lockdown()
                break
                
            time.sleep(0.5) 
        except OSError:
          
            trigger_lockdown()
            break 
        except Exception as e:
            print(f"Error: {e}")
            break

if __name__ == "__main__":
    monitor_trap()