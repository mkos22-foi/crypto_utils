# Cryptographic Encryption Tool

A Python-based application for handling cryptographic workflows with a graphical user interface (GUI). This project demonstrates **symmetric & asymmetric encryption**, **hashing**, and **digital signatures**

> **Note:** This project was developed as part of the **Advanced Operating Systems** course

## 🌟 Key Features

* **Symmetric Encryption:** Uses **Fernet** (AES-based) to encrypt/decrypt files
* **Asymmetric Encryption:** Uses **RSA** (4096-bit) with OAEP padding
* **Key Management:** Generation and storage of Secret, Private, and Public keys
* **Hashing:** Calculates file digests using **SHA-256**
* **Digital Signatures:** Signs and verifies files using RSA and PSS padding
* **GUI:** Modern interface built with **CustomTkinter**

---

## 🚀 Getting Started

To run this project efficiently, ensure you have Python installed. Follow the steps below.

### 1. Set up a Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```
**maxOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

## ⚡ Usage Workflow
1. Run the application: python main.py
2. Enter a message in the text box and click "Pohrani datoteku" (Save file). This creates poruka.txt
3. Generate Keys: Click the buttons to generate Secret, Public, and Private keys
4. Operations: You can now proceed to Encrypt, Decrypt, Calculate Hash, or Sign the message

## 📂 Project Structure
Files generated during runtime are marked with *
```
project/
│
├── asimetricno/      # Stores RSA encryption results
│
├── kljucevi/         # Stores generated cryptographic keys
│
├── simetricno/       # Stores Fernet encryption results
│
├── main.py           # Entry point (GUI Application)
│
├── utils.py          # Core cryptographic logic
│
├── poruka.txt*       # Input message file
├── sazetak.txt*      # Generated SHA-256 hash
├── potpis.txt*       # Generated Digital Signature
│
├── requirements.txt  # Project dependencies
└── README.md         # Documentation
```

## 🛠 Technologies Used
- Python 3
- CustomTkinter (UI)
- CTkMessagebox (Pop-ups)
- Cryptography (Hazmat primitives, Fernet, RSA, SHA256)
