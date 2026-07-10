# 🛡️ Basic Network Sniffer

## 📌 Project Overview

This project is a Python-based Basic Network Sniffer developed as part of the **CodeAlpha Cyber Security Internship**.

The program captures live network packets and extracts useful information such as the Source IP Address, Destination IP Address, Protocol Type, Timestamp, and Packet Payload. It helps in understanding how network communication works and how packets travel across a network.

---

## 🚀 Features

- Capture live network packets
- Display Packet Number
- Display Timestamp
- Display Source IP Address
- Display Destination IP Address
- Identify Protocol (TCP, UDP, ICMP)
- Display Packet Payload (if available)
- Handle packets without payload
- Clean and readable console output

---

## 🛠️ Technologies Used

- Python 3.14
- Scapy
- Wireshark
- Npcap
- PyCharm
- Git & GitHub

---

## 📂 Project Structure

```
Task1_Basic_Network_Sniffer/
│
├── network_sniffer.py
├── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <repository-link>
```

### 2. Install Dependencies

```bash
pip install scapy
```

### 3. Install Wireshark

Download and install **Wireshark** along with **Npcap** from:

https://www.wireshark.org/

---

## ▶️ How to Run

Open the project in PyCharm or VS Code and execute:

```bash
python network_sniffer.py
```

The program captures **10 network packets** and displays their details in the terminal.

---

## 📷 Sample Output

```
============================================================
Packet #1
Time           : 14:30:15
Source IP      : xxx.xxx.xxx.xxx
Destination IP : xxx.xxx.xxx.xxx
Protocol       : TCP
Payload        : b'...'
============================================================
```

---



## 📚 Learning Outcomes

Through this project, I learned:

- Basics of Packet Sniffing
- Working with Scapy
- Understanding IP Packets
- TCP, UDP and ICMP Protocols
- Network Traffic Analysis
- Packet Payload Inspection
- Python Programming for Cyber Security

---

## 👨‍💻 Author

**Dhruv Mathur**

CodeAlpha Cyber Security Intern

GitHub: https://github.com/dhruvmathur78-dev