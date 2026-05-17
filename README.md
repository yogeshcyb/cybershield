# CyberShield: Automated Honey Trap & EDR 🛡️


**Lead Developer:** Yogesh S 


### Technical Concept
This project demonstrates **Deception Technology** and **Endpoint Detection & Response (EDR)**. 

* **The OS Lock:** When a process opens our bait file, the Windows Kernel creates a file handle lock.
* **The OS Error:** Our Python script detects this lock by catching the `OSError` triggered when a file open.
* **Isolation:** The system automatically executes a `netsh` command to disable the Wi-Fi, severing the attacker's connection.

### How to Run
1. Open CMD as **Administrator**.
2. Run `python shield.py`.
3. Open the `PRIVATE_VAULT/Passwords_2026.txt` file to trigger the trap.
