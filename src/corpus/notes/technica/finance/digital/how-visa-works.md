---
tags: [note, technica, finance, fintech]
---

# How Visa Works?

### **How Visa Works: A Technical Breakdown**

Visa is a **global payment network** that facilitates electronic funds transfers between consumers, merchants, and financial institutions. Unlike banks, Visa does not issue cards or hold accounts—it operates the infrastructure that enables secure, real-time transactions.

## **1. Core Components of Visa’s System**

| **Entity** | **Role** |
| --- | --- |
| **Cardholder** | Uses a Visa-branded card (credit/debit/prepaid) issued by a bank. |
| **Issuing Bank** | Provides the card (e.g., Chase, Citi) and manages the cardholder’s account. |
| **Merchant** | Accepts Visa payments via POS terminals or online gateways. |
| **Acquiring Bank** | Processes payments for the merchant (e.g., Stripe, Square). |
| **VisaNet** | Visa’s proprietary **transaction processing network** (handles authorization, clearing, and settlement). |

## **2. Step-by-Step Transaction Flow**

### **A. Authorization (Real-Time)**

1. **Cardholder Initiates Payment**
    - Swipes/taps/enters card details at a merchant’s terminal or online checkout.
    - Transaction data (card number, amount, merchant ID) is encrypted and sent to the **acquiring bank**.
2. **Acquirer Requests Authorization via VisaNet**
    - VisaNet routes the request to the **issuing bank** for approval.
    - The issuer checks:
        - Sufficient funds/credit limit
        - Fraud risk (using AI models for unusual spending patterns)
3. **Approval/Denial**
    - If approved, the issuer reserves the funds and sends an **authorization code** back through VisaNet to the merchant.
    - *Time:* **1–2 seconds** for most transactions.

### **B. Clearing & Settlement (Batch Processing)**

1. **End-of-Day Batch Processing**
    - Merchant sends all authorized transactions to their **acquirer**.
    - Acquirer submits them to **VisaNet**, which forwards them to respective **issuers**.
2. **Settlement (Funds Movement)**
    - VisaNet debits the **issuer’s account** and credits the **acquirer’s account** (typically within **24–48 hours**).
    - The issuer then posts the charge to the **cardholder’s account**.

## **3. Visa’s Technology Stack**

- **VisaNet**: A high-speed, decentralized network processing **~65,000 TPS** (transactions per second).
- **Tokenization**: Replaces card numbers with digital tokens (e.g., Apple Pay, Visa Checkout).
- **Visa Direct**: Enables real-time push payments (like bank-to-bank instant transfers).
- **AI Fraud Detection**: Uses machine learning to flag suspicious transactions.

## **4. Fees & Revenue Model**

Visa earns money via **interchange fees**, paid by merchants and shared among:

| **Fee Type** | **Who Pays?** | **Typical Cost** |
| --- | --- | --- |
| **Interchange Fee** | Merchant’s bank | 1.15%–2.40% (varies by card/region) |
| **Network Fees** | Acquirer/Issuer | ~0.11% + fixed fee |
| **Assessment Fees** | Issuing Bank | ~0.14% of transaction |

*Example:* On a $100 purchase, the merchant may pay ~$2.30 total in fees.

## **5. Security Measures**

- **EMV Chip**: Generates dynamic codes for each transaction (prevents cloning).
- **3D Secure 2.0**: Adds biometric/2FA for online payments.
- **Visa Zero Liability**: Protects cardholders from unauthorized transactions.

## **6. Visa vs. Competitors**

| **Feature** | **Visa** | **Mastercard** | **UnionPay** |
| --- | --- | --- | --- |
| **Global Reach** | 200+ countries | 210+ countries | Dominates China |
| **Market Share** | ~50% of card transactions | ~30% | ~35% (by volume) |
| **Innovation** | Visa Direct, Tokenization | Mastercard Send, Click to Pay | QR-based payments |
