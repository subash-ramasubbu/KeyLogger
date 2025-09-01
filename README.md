# Keylogger — Security Research Project

A minimal Python keylogger built to study keystroke-logging techniques,
credential exposure risks, and the kind of behavioral signals that
endpoint detection (EDR) tools use to flag this class of software.

Built and tested Aug–Sep 2025 as part of independent cybersecurity
research, running entirely inside an isolated VM lab environment
(no network exfiltration, no persistence mechanisms, no deployment
outside the test lab).

## What it does

- Listens for keyboard events using `pynput`
- Handles special keys (Caps Lock, Enter, Space, Esc) and named keys
  (e.g., `[shift]`, `[ctrl]`)
- Writes captured keystrokes to a local log file
- Exits cleanly on `Esc`

## Why this project

Understanding how simple keyloggers work — and how they can be
packaged into standalone executables (e.g., via PyInstaller) — is
useful background for:
- Blue-team detection engineering (what process/behavioral signatures
  would catch this)
- Credential-monitoring risk awareness
- Malware analysis fundamentals

## ⚠️ Responsible use

This code is shared for **educational purposes only**. Do not run it
on any system or account without explicit authorization. Deploying a
keylogger against systems you don't own or lack permission to test is
illegal in most jurisdictions.

## Tech

- Python 3
- `pynput`