# n8n Warehouse Inventory & Automated PDF Pricelist Bot (Starter Kit)

> Self-hosted, **$0/month cloud server cost** automation stack built with **Docker + n8n + Gotenberg 8 + Telegram Bot** for spare-part distributors, wholesalers, workshops, and retail warehouses.

[![Portfolio](https://img.shields.io/badge/Portfolio-hidantec.github.io-ff5c26?style=for-the-badge)](https://hidantec.github.io)
[![Get Pro Kit](https://img.shields.io/badge/Get_Pro_Kit-lynk.id%2Ftecers-22c55e?style=for-the-badge)](https://lynk.id/tecers/xkd7eo9ry7g2)
[![Live Demo Bot](https://img.shields.io/badge/Telegram_Demo-@PJM__Yogyabot-26A5E4?style=for-the-badge&logo=telegram)](https://t.me/PJM_Yogyabot)

---

## Why This Architecture?

Small and medium distributors waste hours every week replying manually to sales reps asking *"Is SKU X still in stock?"* or re-formatting Excel sheets into PDF pricelists.

This starter kit shows the exact **production-proven self-hosted stack** I run 24/7 on local office hardware:
- **n8n (Docker):** Orchestrates Telegram messages, AI natural-language stock search, and Excel/CSV batch updates.
- **Gotenberg 8 (Docker):** Converts dynamic HTML tables into crisp, print-ready **A4 PDF catalogs & pricelists** in < 1 second via HTTP multipart API.
- **Zero Recurring Server Cost:** Runs smoothly on any office PC, mini-PC, or cheap $5 VPS.

```text
Sales Rep (Telegram) ──► n8n Workflow (Docker :5678) ──► Stock Sheet / DB Lookup
                                 │
                                 ▼ (On "/pricelist" command)
                         Gotenberg 8 (Docker :3000) ──► Instant A4 PDF Sent Back to Telegram
```

---

## Quick Start (3 Minutes)

### 1. Start the Container Stack
```bash
docker compose up -d
```
- **n8n UI:** `http://127.0.0.1:5678`
- **Gotenberg PDF API:** `http://127.0.0.1:3000/health`

### 2. Test Instant CSV-to-PDF Pricelist Generation (Zero Dependencies!)
Uses standard Python 3 + local Gotenberg 8:
```bash
python scripts/generate_pricelist_pdf.py samples/sample_stock.csv pricelist_output.pdf
```

### 3. Connect Your Telegram Bot in n8n
1. Create a bot via `@BotFather` in Telegram.
2. In n8n (`http://127.0.0.1:5678`), add a **Telegram API Credential** *(never hardcode tokens inside workflow JSON!)*.
3. Wire `Telegram Trigger` → Stock Lookup (`Read/Write File` / Google Sheets / Postgres) → `HTTP Request` (`POST http://gotenberg:3000/forms/chromium/convert/html`) → `Telegram Send Document`.

---

## Repository Structure

```text
.
├── docker-compose.yml              # Self-hosted n8n + Gotenberg 8 stack
├── samples/
│   └── sample_stock.csv            # Sample spare-parts inventory dataset
├── templates/
│   └── pricelist.html              # Responsive print-ready A4 HTML pricelist template
└── scripts/
    └── generate_pricelist_pdf.py   # Zero-dependency Python -> Gotenberg PDF generator
```

---

## Need the Full Production Setup or Custom Business Automation?

Want this deployed for your **warehouse, workshop, pharmacy, or distributor** with:
- Automatic Excel/XLS bulk stock sync from Telegram
- Smart AI fuzzy search (handles typos & local slang)
- Custom branded multi-page PDF catalogs & role-based access
- WhatsApp Business / Google Sheets / ERP integration

**Get the Ready-to-Import Pro Kit or Explore Our Full ERP Suite:**
- 🌍 **Buy Global Edition on Gumroad ($29 USD — Card / PayPal):** **[https://hidantec.gumroad.com/l/n8n-warehouse-pdf-bot](https://hidantec.gumroad.com/l/n8n-warehouse-pdf-bot)**
- 🛒 **Buy Indonesia Edition on Lynk.id (IDR 199,000):** **[https://lynk.id/tecers/xkd7eo9ry7g2](https://lynk.id/tecers/xkd7eo9ry7g2)**
- 🏆 **Need Full Accounting, Multi-Warehouse Stock & GPS Field Sales? Check TRAJA ERP ($99):** **[https://hidantec.gumroad.com/l/traja-erp](https://hidantec.gumroad.com/l/traja-erp)**
- 🌐 Storefront & Custom Setup: **[https://hidantec.github.io](https://hidantec.github.io)**
- 💬 WhatsApp (Fast Response): **[+62 812-2190-0326](https://wa.me/6281221900326)**
- ✉️ Email: `hidan.tecers@gmail.com`
- 🤖 Live Production Example: **[@PJM_Yogyabot](https://t.me/PJM_Yogyabot)**

---

## License
MIT License — free to use, modify, and self-host.
