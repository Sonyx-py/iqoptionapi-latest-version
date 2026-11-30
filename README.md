# IQ Option API — Community-Maintained Python Client

> An independently maintained continuation of the Python `iqoptionapi` project, updated to work with newer IQ Option web and WebSocket behaviour and expanded to support additional instrument categories.

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Status](https://img.shields.io/badge/status-community--maintained-blue)](#project-status)
[![Contributions](https://img.shields.io/badge/contributions-welcome-brightgreen)](#contributing)

## Overview

This repository builds on the original [`Lu-Yi-Hsun/iqoptionapi`](https://github.com/Lu-Yi-Hsun/iqoptionapi) project.

The upstream client was a valuable foundation, but parts of its request and WebSocket implementation no longer matched the platform's newer communication behaviour. Over several years, I investigated those changes, traced the interaction between the HTTP and WebSocket clients, and updated the implementation so that it could communicate with the current platform.

The maintained version adds or restores practical support for:

- Stocks
- Cryptocurrencies
- Commodities
- Updated platform instruments, with further catalogue work still in progress

Binary and turbo options have **not** been validated or actively maintained in this fork. Contributions in those areas are welcome.

## Why This Fork Exists

I initially attempted to contribute the changes upstream, but the updates were not merged and the original repository did not appear to be actively accepting them. This fork therefore preserves the original project's value while providing a working, community-maintained path for users affected by changes to IQ Option's internal communication protocol.

This project also documents a substantial software-engineering exercise involving:

- Reading, understanding, and extending an unfamiliar codebase
- Debugging an undocumented WebSocket protocol
- Reverse-engineering request and response flows through observation and testing
- Coordinating authentication and session state between HTTP and WebSocket clients
- Updating stale request payloads, message structures, and instrument definitions
- Identifying request-efficiency issues in a stateful, asynchronous connection
- Adding diagnostic output to make protocol behaviour easier to inspect and refine
- Maintaining compatibility as a third-party platform changes over time

## Key Improvements

### Modernised WebSocket communication

Updated request construction and message handling to reflect newer platform behaviour. This includes work around connection state, request sequencing, response interpretation, and the coordination of asynchronous messages.

### Expanded instrument support

Added support for buying or interacting with instrument categories that were not working through the older implementation:

- Stocks
- Cryptocurrencies
- Commodities

The available-instrument catalogue has also been updated, although it is not yet complete and may change as the platform changes.

### Easier debugging and extension

Selected diagnostic `print` statements have intentionally been retained. They expose useful request, response, and state information so developers can:

- Follow the WebSocket message flow
- Identify changed payloads or instrument identifiers
- Diagnose failed or delayed requests
- Fine-tune their own implementations
- Contribute fixes when the platform changes

> **Production note:** These statements are useful during investigation, but applications should replace them with Python's `logging` module and appropriate log levels before production use. Never log passwords, session cookies, authentication tokens, or other secrets.

## Architecture at a Glance

```text
User application
      |
      v
Stable/high-level API
      |
      +--------------------+
      |                    |
      v                    v
HTTP client          WebSocket client
(authentication,     (live commands,
session setup)       subscriptions, responses)
      |                    |
      +----------+---------+
                 |
                 v
          IQ Option platform
```

A typical connection depends on both transports:

1. The HTTP client establishes or refreshes authenticated session state.
2. The WebSocket client opens a persistent connection using that state.
3. Commands are sent as structured messages over the socket.
4. Asynchronous responses are matched to the relevant request or subscription.
5. Connection health, timing, and shared state must be handled carefully to avoid duplicate, stale, or unnecessary requests.

## Installation

Clone this maintained fork and install it locally:

```bash
git clone https://github.com/<your-github-username>/<your-repository-name>.git
cd <your-repository-name>
python -m pip install -e .
```

Replace the placeholders with the URL and directory name of this repository.

Use a virtual environment to keep dependencies isolated:

```bash
python -m venv .venv

# Linux/macOS
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install -e .
```

## Quick Start

The inherited high-level client is typically imported as follows:

```python
from iqoptionapi.stable_api import IQ_Option

client = IQ_Option("your-email@example.com", "your-password")
connected, reason = client.connect()

if not connected:
    raise ConnectionError(f"Unable to connect: {reason}")

print("Connected successfully")
```

Use environment variables rather than hard-coding credentials:

```python
import os
from iqoptionapi.stable_api import IQ_Option

email = os.environ["IQOPTION_EMAIL"]
password = os.environ["IQOPTION_PASSWORD"]

client = IQ_Option(email, password)
connected, reason = client.connect()

if not connected:
    raise ConnectionError(f"Unable to connect: {reason}")
```

> Method names, instrument identifiers, order parameters, and platform behaviour can change. Review the current source and examples before placing any order, and test with a practice account first.

## Supported and Untested Areas

| Area | Status | Notes |
|---|---|---|
| Authentication and session setup | Maintained | Depends on current platform behaviour |
| HTTP/WebSocket coordination | Updated | Core focus of this fork |
| Stocks | Added/updated | Validate instrument availability before use |
| Cryptocurrencies | Added/updated | Availability may vary |
| Commodities | Added/updated | Availability may vary |
| Instrument catalogue | In progress | Contributions and corrections are welcome |
| Binary options | Not validated | Community contributions welcome |
| Turbo options | Not validated | Community contributions welcome |

## Project Status

This is an **unofficial, community-maintained client** for an undocumented interface. It is not endorsed by, affiliated with, or supported by IQ Option.

Because the client depends on internal platform behaviour:

- Endpoints, payloads, message names, and instrument identifiers may change without notice.
- Features may stop working even when this repository has not changed.
- Automated tests cannot guarantee compatibility with a live third-party service.
- Users should expect to inspect logs and adapt the implementation when protocol changes occur.

## Responsible Use and Risk Notice

This software is provided for education, interoperability research, and developer experimentation. It does not provide financial advice and does not guarantee order execution, platform availability, accuracy, profitability, or fitness for a particular purpose.

Before using it:

- Review IQ Option's current terms, policies, and any API or automation restrictions that apply to your account and location.
- Confirm that your use complies with applicable laws and regulations.
- Start with a practice account and low-risk tests.
- Add timeouts, rate controls, reconnection limits, idempotency safeguards, and order verification to your application.
- Never commit credentials, cookies, tokens, account identifiers, or captured private traffic.
- Treat all trading as financially risky. You are responsible for any orders submitted through software built with this project.

## Diagnostics

The retained diagnostic output is intended to make undocumented message flows more transparent. When reporting a problem, capture only the minimum information required and redact:

- Email addresses and account IDs
- Passwords
- Session cookies
- Authentication tokens
- Personal data
- Balances and private order information

A useful issue report includes:

```text
Operating system:
Python version:
Package commit or version:
Practice or live account:
Instrument category:
Minimal reproducible example:
Expected behaviour:
Actual behaviour:
Redacted logs:
```

## Contributing

Contributions are welcome, particularly for:

- Binary and turbo option compatibility
- Newly listed or missing instruments
- Protocol changes and message schemas
- Replacing temporary prints with structured logging
- Request correlation, timeout handling, and reconnection behaviour
- Tests and reproducible fixtures with all sensitive data removed
- Documentation and runnable examples

Recommended workflow:

1. Fork the repository.
2. Create a focused branch, for example `fix/websocket-request-correlation`.
3. Keep changes small and explain the observed protocol behaviour.
4. Add or update tests where practical.
5. Remove credentials and private account data from code, fixtures, screenshots, and logs.
6. Open a pull request describing the problem, the change, and how it was tested.

## Roadmap

- [ ] Complete and verify the instrument catalogue
- [ ] Replace remaining diagnostic prints with configurable structured logging
- [ ] Improve request/response correlation and timeout handling
- [ ] Add repeatable tests for HTTP and WebSocket interactions
- [ ] Add examples for supported stocks, cryptocurrencies, and commodities
- [ ] Document known message types and discovered schemas
- [ ] Validate community contributions for binary and turbo options
- [ ] Add continuous integration for supported Python versions

## Attribution

This repository is derived from the work in [`Lu-Yi-Hsun/iqoptionapi`](https://github.com/Lu-Yi-Hsun/iqoptionapi), which itself carries the history and contributions of its earlier authors and contributors. Their work provided the foundation for this maintained version.

Please preserve the original copyright notices, contributor history, and licence terms when redistributing or modifying the project. Review the repository's existing licence before publishing this fork and ensure that this README's licence section matches it exactly.

## Licence

This project remains subject to the licence included in the source repository. See [`LICENSE`](LICENSE) for the applicable terms.

If no licence file is currently present, do not assume permission to relicense the inherited code. Resolve the licensing position before distributing the fork.

## Acknowledgements

Thank you to Lu-Yi-Hsun and the earlier contributors whose work made this continuation possible, and to everyone who reports protocol changes, updates instruments, improves reliability, or contributes documentation.
