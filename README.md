AI-Powered Phishing Detection Tool

A lightweight cybersecurity tool that detects phishing URLs using efficient data
structures and an AI-inspired risk scoring mechanism.

This project focuses on **fast detection, explainability, and real-world relevance**
rather than heavy black-box models.


 Key Features
- Detects known phishing URLs using a **Bloom Filter** (fast probabilistic lookup)
- Identifies suspicious URL patterns using a **Trie-based matcher**
- Computes a **risk score (0–100)** to classify URLs as Safe or Phishing
- Simple and interactive **command-line interface**



How It Works
1. **Bloom Filter** checks whether a URL matches previously known phishing URLs  
2. **Trie-based pattern detection** scans for common phishing keywords  
3. **Risk Scoring Engine** combines signals to produce a final risk score  
4. URLs are classified based on a configurable threshold  

This layered approach mirrors how many real-world security systems perform
early-stage threat detection.


Tech Stack
- **Language:** Python  
- **Core Concepts:**  
  - Data Structures (Bloom Filter, Trie)  
  - Risk Scoring Logic  
  - Cybersecurity Fundamentals

EXAMPLE:
Enter a URL: login-paypal-security.com
Risk Score: 80
PHISHING DETECTED

Enter a URL: google.com
Risk Score: 0
SAFE WEBSITE

FUTURE IMPROVEMENTS: 
Integrate real-time reputation checks,
Train a machine learning model on phishing datasets,
Add browser extension or GUI interface and
Improve URL feature extraction and scoring logic

