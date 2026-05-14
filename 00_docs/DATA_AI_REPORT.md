# 📊 ZeTheta Database & AI Capability Report

This report provides an overview of the data architecture used by your Vanna AI (Llama 3.3) agent. It explains what data is available, how it’s structured, and what business insights you can extract.

---

## 1. Core Data Pillars
Your system is trained on three main categories of data.

### A. The Financial Ecosystem (Trading Simulation)
*   **What it is:** The master registry and transaction logs for the gamified trading platform.
*   **Key Tables:** `zethea_2_script_master`, `zethea_2_scrip_transaction`, `zethea_2_script_rates`.
*   **Data Types:** 
    *   Instrument metadata (Symbols, ISIN, Industry, Company names).
    *   Trading activity (Buy/Sell units, prices, timestamps).
    *   Live/Historical market rates.

### B. The User Economy (Wallets & Identity)
*   **What it is:** The internal "bank" for students and their identity links.
*   **Key Tables:** `zethea_2_wallet_transaction`, `zethea_2_wc_customer_lookup`.
*   **Data Types:** 
    *   Wallet balances (Credits vs. Debits).
    *   Transaction remarks (Why money was moved).
    *   Student identities (Linking usernames to order IDs and transaction IDs).

### C. The WorkBridge Platform (Enrollments)
*   **What it is:** Data from the WooCommerce-based project enrollment system.
*   **Key Tables:** `zethea_2_wc_orders`, `zethea_2_woocommerce_order_items`.
*   **Data Types:** 
    *   Enrollment status (Completed, Pending, Cancelled).
    *   Project names (The specific internship or course a student joined).
    *   Revenue and timing (When they enrolled and for how much).

---

## 2. What Can You Ask? (Query Scope)

The AI is designed to bridge the gap between these silos. You can ask queries across four main "Insight Zones":

### 📈 User Performance & Activity
*   Identify the most active traders or students.
*   Rank users by their current simulation wallet balance.
*   Track student activity over time.

### 💰 Revenue & Enrollment Analytics
*   Calculate total revenue from project enrollments.
*   Identify the most popular projects or courses.
*   Analyze enrollment trends (e.g., "How many students joined this week?").

### 🏗️ Market & Portfolio Research
*   Search for specific financial instruments by industry or "house" (chairman).
*   Analyze the distribution of stocks in the simulation master list.
*   Compare different sectors (e.g., "How many IT companies are in the registry?").

### 🔗 Cross-Silo Insights (Advanced)
*   Link student identities to their specific trading success.
*   See which projects are being taken by the top traders.
*   Verify wallet transactions against enrollment orders.

---

## 3. Important Rules for the AI
To keep the AI accurate, the system follows these internal logic guidelines:
*   **Identity Mapping:** It knows that student names live in the `customer_lookup` table, not a generic "users" table.
*   **Financial Logic:** It understands that `cr` is a Credit (Balance Increase) and `dr` is a Debit (Balance Decrease).
*   **Data Cleanliness:** It is instructed to ignore "noise" tables (like security logs or task schedulers) to ensure SQL generation is clean and fast.

---
**Report Generated:** May 2026
**Engine:** Vanna AI + Groq (Llama 3.3 70B)
