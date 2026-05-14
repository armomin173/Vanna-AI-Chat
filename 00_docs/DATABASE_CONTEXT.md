# Database Context: ZeTheta FinTech Ecosystem

The `zetheta_db` is the backbone of the ZeTheta FinTech platform, supporting gamified simulations, user wallets, and project assessments.

## 1. Core Pillars

### A. Gamified Simulation Data
*   **`zethea_2_script_master`**: Master registry of ~60k financial instruments (Stocks, ETFs) for simulation.
*   **`zethea_2_scrip_transaction`**: Records of "Buy/Sell" actions within the simulations.
*   **`zethea_2_script_rates`**: Market data feeds used to price simulation trades.

### B. User Economy & WorkBridge
*   **`zethea_2_wallet_transaction`**: Internal currency for the simulation and platform services.
*   **`zethea_2_wc_orders`**: Enrollment in experiential programs (Internships/Externships).
*   **`zethea_2_user_scrip`**: Portfolios built by students during their projects.

## 2. Business Logic for AI
*   **Simulation vs. Reality:** Transactions in `scrip_transaction` represent simulated market activity.
*   **Project Assessments:** Orders often represent a student's entry into a specific "WorkBridge" project.

### A. Core E-Commerce (WooCommerce)
Tables prefixed with `zethea_2_wc_` and `zethea_2_woocommerce_`:
*   `zethea_2_wc_orders`: Primary table for customer orders.
*   `zethea_2_wc_order_stats`: Summary stats for orders (useful for revenue queries).
*   `zethea_2_wc_product_meta_lookup`: Product attributes and inventory.
*   `zethea_2_wc_customer_lookup`: Customer profiles and links to users.

### B. Content & Users (WordPress Core)
*   `zethea_2_posts`: Contains products, pages, and blog posts.
*   `zethea_2_users`: User credentials and base profiles.
*   `zethea_2_options`: Site-wide configuration settings.

### C. Custom Modules (Inferred)
Tables containing "script" and "scrip":
*   `zethea_2_script_master`: Likely a master list of scripts or financial instruments.
*   `zethea_2_scrip_transaction`: Transaction logs related to scripts.
*   `zethea_2_script_rates`: Historical or current rate information.
*   `zethea_2_user_scrip`: Links between users and their scripts/instruments.
*   `zethea_2_wallet_transaction`: Internal wallet or credit system logs.

## 3. Key Relationships for Vanna AI
When training, the AI will need to understand how these custom tables link to the WooCommerce tables (e.g., how a `wallet_transaction` relates to a `wc_order`).

## 4. Next Steps for Exploration
*   Examine the columns of `zethea_2_script_master` to understand what a "script" represents.
*   Look at `zethea_2_scrip_transaction` to see the flow of data/money.
*   Run sample counts on core tables to understand the data volume.
