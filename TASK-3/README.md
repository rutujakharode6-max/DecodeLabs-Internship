# TASK-3: Random Password Generator 🔐

> **DecodeLabs Internship — Task 3**

A visually stunning password generator built in **pure Python** — available in both **Terminal** and **Browser** editions. Zero external dependencies required.

---

## 📁 Files

| File | Description |
|---|---|
| `password_generator.py` | Terminal UI with ANSI colors, ASCII art, animations |
| `password_generator_web.py` | Browser UI at `localhost:8080` — threaded Python web server |

---

## 🚀 How to Run

### Terminal Version
```bash
python password_generator.py
```

### Browser Version
```bash
python password_generator_web.py
# Opens http://localhost:8080 automatically
```

### Prerequisites
- Python 3.10+
- No `pip install` needed — **100% Python standard library**

---

## ✨ Features

- **ASCII Art Welcome Screen** with animated typing effect
- **Loading Animations** — spinner + dots: `⚙ Initializing security module......`
- **Menu-Driven Interface** with box borders:
  ```
  ╔════════════════════════════════════════╗
  ║        PASSWORD GENERATOR  v2.0        ║
  ╠════════════════════════════════════════╣
  ║  1.  Quick Generate  (default settings)║
  ║  2.  Custom Generate  (fine-grained)   ║
  ║  3.  Batch Generate  (multiple at once)║
  ║  4.  Exit                              ║
  ╚════════════════════════════════════════╝
  ```
- **Custom Generate** with toggle checkboxes: `[✓]` or `[✗]` per character type
- **Character Pool Summary** displayed before generating
- **Password Strength Meter**: `████████████████░░░░  STRONG`
- **Highlighted Result Box** with copy instruction
- **Status Indicators**: `✓ Complete!` · `✗ Error:` · `⚙ Processing...` · `⚠ Warning` · `ℹ Info`
- **Batch Generate**: Up to 20 passwords at once
- **Browser Edition**: Glassmorphism dark UI, animated orbs, REST API, one-click copy

---

## 🔧 Modules Used

| Module | Purpose |
|---|---|
| `random` | Password character selection & shuffle |
| `string` | Character pool constants (uppercase, digits, punctuation, etc.) |
| `time` | `time.sleep()` for typing/loading animations |
| `os` / `sys` | Terminal clear, ANSI color setup |
| `io` | UTF-8 stdout wrapper for Windows |
| `http.server` | Localhost web server (browser version) |
| `json` | API request/response serialization |

---

## 🌐 Browser REST API

```
GET /api/generate?length=16&upper=1&lower=1&digits=1&symbols=1
GET /api/generate?length=20&count=5&upper=1&lower=1&digits=1&symbols=0
```

---

## 👩‍💻 Author

**Rutuja Kharode** — [GitHub](https://github.com/rutujakharode6-max)
