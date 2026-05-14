# ZeTheta Database Metadata Documentation

This document provides a detailed breakdown of the `zetheta_db` schema, categorizing tables by their utility for the Vanna AI Text-to-SQL interface.

## 1. High-Value Tables (Core Business Logic)

These tables contain the primary data for financial analysis, trading simulations, and e-commerce performance.

### A. Financial & Trading Tables
| Table Name | Description | Key Columns |
| :--- | :--- | :--- |
| `zethea_2_script_master` | Registry of all financial instruments (Stocks/Equities). | `scripcode`, `scrip_name`, `symbol`, `industry`, `isin`, `house`, `chairman` |
| `zethea_2_scrip_transaction` | Logs of trading activity or instrument interactions. | `transaction_id`, `user_id`, `units`, `unit_price`, `total`, `scrip_id`, `transaction_type` |
| `zethea_2_wallet_transaction` | Internal user credit/wallet system. | `transaction_id`, `user_id`, `amount`, `balance`, `type` (Credit/Debit), `status`, `remark` |
| `zethea_2_user_scrip` | User-specific tracking or portfolio links. | `user_id`, `scrip` (JSON/Longtext), `label` |

### B. E-Commerce (WooCommerce) Tables
| Table Name | Description | Key Columns |
| :--- | :--- | :--- |
| `zethea_2_wc_orders` | Detailed order records. | `id`, `status`, `total_amount`, `customer_id`, `billing_email`, `date_created_gmt` |
| `zethea_2_wc_order_stats` | Aggregated statistics for reporting. | `order_id`, `total_sales`, `tax_total`, `net_total`, `num_items_sold`, `date_created` |
| `zethea_2_wc_customer_lookup` | Links users to order history. | `customer_id`, `user_id`, `username`, `email`, `date_last_active` |

---

## 2. Medium-Value Tables (Contextual Data)

These tables provide supporting information about users and content.

| Table Name | Description | Utility |
| :--- | :--- | :--- |
| `zethea_2_users` | Core user accounts. | Joining transactions/orders to specific names/emails. |
| `zethea_2_posts` | Internship/Course listings. | Identifying what products or internships correspond to orders. |
| `zethea_2_script_rates` | Historical price data. | Trend analysis and valuation of holdings. |

---

## 3. Low-Value Tables (Infrastructure Noise)

**DO NOT TRAIN** Vanna AI on these tables. They are administrative and will degrade query accuracy.

*   `zethea_2_actionscheduler_*`: Background task logs.
*   `zethea_2_aiowps_*`: All-In-One WP Security logs and lockdowns.
*   `zethea_2_yoast_*`: SEO metadata and indexing status.
*   `zethea_2_redirection_*`: URL redirection logs.
*   `zethea_2_options`: Global site settings (mostly static).

---

## 4. Key Relationships & Joins

To generate accurate SQL, Vanna AI should be aware of these primary links:

1.  **User Transactions:** 
    `zethea_2_users.ID` -> `zethea_2_scrip_transaction.user_id`
    `zethea_2_users.ID` -> `zethea_2_wallet_transaction.user_id`
2.  **Order Analytics:**
    `zethea_2_wc_orders.id` -> `zethea_2_wc_order_stats.order_id`
    `zethea_2_users.ID` -> `zethea_2_wc_customer_lookup.user_id`
3.  **Financial Instrument Details:**
    `zethea_2_scrip_transaction.scrip_id` -> `zethea_2_script_master.scripcode` (Note: verify if `scrip_id` maps to `scripcode` or `fincode`).
