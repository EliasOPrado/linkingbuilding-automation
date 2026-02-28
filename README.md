# 🔗 Link Building Automation

An automated link building and prospect discovery system built with Django.

This project performs structured scraping to discover websites (prospects) from curated sources such as GitHub repositories, resource pages, and other aggregators.

---

# 🚀 Project Overview

The system is designed to work in **levels of scraping**.

Currently implemented:

## ✅ Level 1 — Initial Scraping

At this stage, the system:

1. Starts from a base URL
2. Applies user-defined keywords
3. Generates a list of pages (Sources)
4. Extracts all external links from each page
5. Saves each extracted link as a Prospect

---

## 🧠 Architecture Flow (Level 1)

![Initial Scraping Flow](images/img.png)

---

# 🔎 How It Works

### Step 1 — Base Search
- User defines:
  - Base URL
  - Keywords
- System searches pages using those keywords.

### Step 2 — Source Creation
- Each discovered page is saved as a **Source**.
- A Source represents a page that contains potential outbound links.

### Step 3 — Prospect Extraction
- For each Source:
  - All links are extracted
  - Each valid domain is stored as a **Prospect**
  - Unique constraint prevents duplicate prospects per source

---

# 🗂 Data Model Logic

### Source
Represents a page that contains outbound links.

### Prospect
Represents a discovered website/domain extracted from a Source.

Unique rule: