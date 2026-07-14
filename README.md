# 🛰️ Project Sentinel

> **An autonomous, local-first AI Intelligence Officer built with OpenClaw, Ollama, and modern AI engineering principles.**

---

# Overview

Project Sentinel is a production-oriented AI engineering project that automatically collects, filters, ranks, analyzes, and delivers high-quality Artificial Intelligence news from trusted sources.

Unlike traditional AI news aggregators, Project Sentinel focuses on **high-signal engineering intelligence** instead of generic AI headlines.

The system is designed to run locally whenever possible while maintaining a modular, scalable, and production-ready architecture.

---

# Features

* Multi-source AI news collection
* Intelligent duplicate removal
* Quality filtering
* Importance ranking
* Event extraction
* AI-generated summaries
* AI-generated significance analysis
* AI-generated "Why It Matters"
* Automatic tag generation
* Markdown report generation
* Telegram delivery
* WhatsApp delivery
* Daily scheduled execution
* Local AI support using OpenClaw + Ollama

---

# Architecture

Project Sentinel follows a modular software architecture.

```
Collectors
      ↓
Filtering Engine
      ↓
Ranking Engine
      ↓
Event Builder
      ↓
Event Enricher
      ↓
Markdown Generator
      ↓
Telegram / WhatsApp Delivery
```

---

# Technology Stack

| Component        | Technology            |
| ---------------- | --------------------- |
| AI Agent         | OpenClaw              |
| Local LLM        | Ollama                |
| LLM Provider     | OpenRouter / OpenClaw |
| Containerization | Docker                |
| Language         | Python                |
| Version Control  | Git                   |
| Documentation    | Markdown + Notion     |

---

# Current Version

**Version:** v0.10.0

**Status:** Public Release

---

# Roadmap

## Completed

* Project foundation
* Multi-source collection
* Filtering engine
* Ranking engine
* Event Builder
* Event Enrichment
* Markdown reporting
* Telegram integration
* WhatsApp integration
* Daily scheduling architecture

## Planned

* Instagram publishing
* YouTube publishing
* Additional collectors
* Local-first intelligence improvements

---

# Installation

```bash
git clone <repository-url>
cd Project-Sentinel
pip install -r requirements.txt
```

Create your own:

* `.env`
* `config/telegram.yaml`
* `config/whatsapp.yaml`

using the provided examples.

---

# License

MIT License

---

Project Sentinel is developed as a long-term AI engineering project focused on production-quality architecture, local AI, automation, and intelligent information delivery.
