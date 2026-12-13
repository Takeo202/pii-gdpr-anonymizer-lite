# pii-gdpr-anonymizer-lite

Minimal, zero-dependency Python CLI utility using the Python standard library (`re`, `sys`, `argparse`) to mask common Personally Identifiable Information (emails, phone numbers, IPv4 addresses, IBANs, and card-like digits) before sharing logs or prompts with external LLMs.

> **Need custom regex rules, reversible placeholders & instant browser redaction?**  
> Try the zero-install browser interface on **[AIANDIA Sensitive Data Anonymizer (PII / GDPR Sanitizer)](https://www.aiandia.com/en/applications/anonymiseur-donnees-sensibles-pii-rgpd/)**.

## Quick Start

```bash
python anonymize_pii.py notes.txt > sanitized.txt
