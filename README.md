# 🔒 LexiGuard

### AI-powered legal document analysis with deep regulatory reasoning

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Legal Tech](https://img.shields.io/badge/domain-legal--tech-green.svg)]()
[![Compliance](https://img.shields.io/badge/regulations-GDPR%20%7C%20CCPA%20%7C%20MiCA-orange.svg)]()

---

## The Problem

Legal document review is broken:

- **Lawyers spend 60% of their time** on routine document review — manually reading contracts line by line
- **Contracts contain hidden risks** buried in dense legal language that even experienced professionals miss
- **Compliance checking is manual and error-prone** — tracking GDPR, CCPA, MiCA, DORA, SOX requirements across hundreds of documents is unsustainable
- **Plain-language summaries don't exist** — stakeholders sign documents they don't fully understand
- **Cross-jurisdictional analysis** requires expensive specialist knowledge for every agreement

## The Solution

**LexiGuard** is an autonomous legal analysis agent that:

1. **Parses** contracts and policies into structured, analyzable components
2. **Analyzes** each clause through a 12-step reasoning chain
3. **Checks compliance** against major regulatory frameworks (GDPR, CCPA, MiCA, DORA, SOX)
4. **Scores risk** with detailed category breakdown
5. **Explains in plain language** so anyone can understand what they're signing

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        LexiGuard Analysis Pipeline                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌──────────────┐    ┌──────────────┐                                       │
│  │   Contract   │    │   Privacy    │                                       │
│  │   Document   │    │   Policy     │                                       │
│  └──────┬───────┘    └──────┬───────┘                                       │
│         │                   │                                               │
│         ▼                   ▼                                               │
│  ┌──────────────┐    ┌──────────────┐                                       │
│  │   Contract   │    │    Policy    │                                       │
│  │    Parser    │    │    Parser    │                                       │
│  │              │    │              │                                       │
│  │ • Clauses    │    │ • Data       │                                       │
│  │ • Parties    │    │   practices  │                                       │
│  │ • Obligations│    │ • User rights│                                       │
│  │ • Terms      │    │ • Liability  │                                       │
│  └──────┬───────┘    └──────┬───────┘                                       │
│         │                   │                                               │
│         └────────┬──────────┘                                               │
│                  │                                                          │
│                  ▼                                                          │
│  ┌──────────────────────────────────────────────────┐                       │
│  │          Clause Analyzer (12-Step Reasoning)      │                       │
│  │                                                   │                       │
│  │  1. Classification    7. Negotiation Leverage     │                       │
│  │  2. Legal Basis       8. Regulatory Cross-Ref     │                       │
│  │  3. Risk Assessment   9. Financial Exposure       │                       │
│  │  4. Jurisdiction     10. Remediation              │                       │
│  │  5. Ambiguity        11. Confidence Scoring       │                       │
│  │  6. Enforcement      12. Executive Summary        │                       │
│  └──────────────────────┬───────────────────────────┘                       │
│                         │                                                   │
│              ┌──────────┴──────────┐                                        │
│              ▼                     ▼                                        │
│  ┌──────────────────┐  ┌──────────────────┐                                │
│  │  Compliance      │  │   Risk Scorer    │                                │
│  │  Checker         │  │                  │                                │
│  │                  │  │ • Financial      │                                │
│  │ • GDPR           │  │ • Legal          │                                │
│  │ • CCPA           │  │ • Compliance     │                                │
│  │ • MiCA           │  │ • Operational    │                                │
│  │ • DORA           │  │ • Data Security  │                                │
│  │ • SOX            │  │ • IP             │                                │
│  │ • Consumer Prot. │  │ • + 4 more       │                                │
│  └────────┬─────────┘  └────────┬─────────┘                                │
│           │                     │                                           │
│           └──────────┬──────────┘                                           │
│                      │                                                      │
│                      ▼                                                      │
│  ┌──────────────────────────────────────────────────┐                       │
│  │            Summary Generator                      │                       │
│  │                                                   │                       │
│  │  • Plain-language contract summary                │                       │
│  │  • Privacy policy analysis                        │                       │
│  │  • Risk dashboard with visual scoring             │                       │
│  │  • Multi-document comparison reports              │                       │
│  └──────────────────────────────────────────────────┘                       │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## 🧠 12-Step Reasoning Chain

Every clause is analyzed through a comprehensive reasoning chain that mimics how an experienced attorney would review a document:

| Step | Name | What It Does |
|------|------|-------------|
| 1 | **Clause Classification** | Identifies clause type (liability, payment, IP, etc.) and sub-types |
| 2 | **Legal Basis** | Maps to applicable legal frameworks and regulatory provisions |
| 3 | **Risk Assessment** | Evaluates inherent risk using pattern matching and heuristics |
| 4 | **Jurisdiction Comparison** | Compares treatment across US, EU, UK, APAC jurisdictions |
| 5 | **Ambiguity Detection** | Identifies vague terms ("reasonable", "material", "best efforts") |
| 6 | **Enforcement Likelihood** | Estimates whether the clause would hold up in court |
| 7 | **Negotiation Leverage** | Suggests specific negotiation points and market-standard alternatives |
| 8 | **Regulatory Cross-Reference** | Checks alignment with GDPR, CCPA, MiCA, DORA, SOX |
| 9 | **Financial Exposure** | Estimates financial risk — uncapped liability, penalty clauses |
| 10 | **Remediation** | Suggests protective modifications and protective language |
| 11 | **Confidence Scoring** | Rates the analysis confidence based on evidence quality |
| 12 | **Executive Summary** | Generates a plain-language explanation anyone can understand |

## 📊 Token Usage & Cost Estimates

LexiGuard uses substantial AI processing for thorough analysis:

| Analysis Type | Tokens per Document | Notes |
|--------------|-------------------|-------|
| Single clause analysis | 60K – 100K | Full 12-step reasoning chain |
| Full contract analysis | 2M – 5M | All clauses + compliance + risk |
| Compliance check | 1M – 3M | All applicable regulations |
| **Daily capacity** | **20M+** | ~50-100 contracts per day |

> 💡 **Cost optimization**: Use `gpt-4o-mini` for routine analysis (~$0.02/contract) or `gpt-4o` for critical documents (~$0.50/contract).

## 📜 Supported Regulations

| Regulation | Scope | Key Provisions |
|-----------|-------|---------------|
| **GDPR** | EU data protection | Art. 5-7 (principles), Art. 12-22 (rights), Art. 25 (by design), Art. 28 (processors), Art. 33 (breach), Art. 35 (DPIA), Art. 44-49 (transfers) |
| **CCPA** | California privacy | §1798.100-140 (right to know, delete, opt-out, non-discrimination) |
| **MiCA** | EU crypto-assets | Authorization, white papers, consumer protection, market abuse prevention |
| **DORA** | EU financial ICT | Risk management, incident reporting, resilience testing, third-party risk |
| **SOX** | US financial reporting | §302 (certification), §404 (internal controls), §409 (disclosure), §802 (records) |
| **Consumer Protection** | Global | EU Consumer Rights Directive, FTC Act §5, UK Unfair Contract Terms Act |

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/Bulubulu1230/lexiguard.git
cd lexiguard

# Install dependencies
pip install -r requirements.txt

# Or install as a package
pip install -e .
```

### Analyze a Contract

```python
import asyncio
from src.engines.lexiguard_engine import LexiGuardEngine, AnalysisConfig

async def analyze():
    config = AnalysisConfig(
        jurisdictions=["US", "EU"],
        regulations=["GDPR", "CCPA"],
    )

    engine = LexiGuardEngine(config=config)

    with open("my_contract.txt") as f:
        contract_text = f.read()

    result = await engine.analyze_contract(contract_text)

    print(result.risk_dashboard)
    print(result.plain_language_summary)
    print(result.compliance_report.summary)

asyncio.run(analyze())
```

### Check a Privacy Policy

```python
import asyncio
from src.engines.lexiguard_engine import LexiGuardEngine

async def check():
    engine = LexiGuardEngine()

    with open("privacy_policy.txt") as f:
        policy_text = f.read()

    result = await engine.analyze_policy(policy_text)

    # See what data they collect
    for practice in result.parsed_policy.data_practices:
        print(f"📊 {practice.category}: {practice.description}")
        print(f"   Sharing: {'Yes' if practice.shared_with_third_parties else 'No'}")

    # See your rights
    for right in result.parsed_policy.user_rights:
        print(f"👤 {right.right_name}")

asyncio.run(check())
```

### Run Examples

```bash
# Analyze a sample SaaS contract
python examples/analyze_contract.py

# Check a sample privacy policy
python examples/check_privacy_policy.py
```

## 📁 Project Structure

```
lexiguard/
├── src/
│   ├── __init__.py
│   ├── parsers/
│   │   ├── __init__.py
│   │   ├── contract_parser.py      # Parse contracts into structured clauses
│   │   └── policy_parser.py        # Parse privacy policies and ToS
│   ├── analyzers/
│   │   ├── __init__.py
│   │   ├── clause_analyzer.py      # 12-step deep clause analysis
│   │   ├── compliance_checker.py   # GDPR, CCPA, MiCA, DORA, SOX checks
│   │   └── risk_scorer.py          # Risk scoring with category breakdown
│   ├── engines/
│   │   ├── __init__.py
│   │   ├── lexiguard_engine.py     # Main orchestrator
│   │   └── summary_generator.py    # Plain-language summaries & dashboards
│   └── utils/
│       ├── __init__.py
│       ├── ai_client.py            # LLM API client with token tracking
│       └── legal_knowledge.py      # Legal reference data & jurisdiction rules
├── config/
│   └── default.yaml                # Default configuration
├── examples/
│   ├── analyze_contract.py         # Contract analysis example
│   └── check_privacy_policy.py     # Privacy policy check example
├── tests/
│   └── __init__.py
├── requirements.txt
├── setup.py
├── LICENSE                         # MIT License
├── .gitignore
└── README.md
```

## ⚙️ Configuration

LexiGuard is configured via `config/default.yaml` or programmatically:

```yaml
# Supported jurisdictions for analysis
jurisdictions:
  - US
  - EU
  - UK
  - APAC

# Regulations to check
regulations:
  - GDPR
  - CCPA
  - MiCA
  - DORA
  - SOX
  - Consumer Protection

# AI model settings
ai:
  model: gpt-4o-mini        # or gpt-4o, claude-3-sonnet, etc.
  temperature: 0.3           # lower = more deterministic
  max_tokens: 4096
  chain_of_thought: true

# Risk scoring weights
risk_weights:
  financial: 1.5
  legal: 1.3
  compliance: 1.4
  data_security: 1.2
  # ... see full config
```

## 🔧 Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | API key for LLM provider | (required) |
| `OPENAI_BASE_URL` | API base URL | `https://api.openai.com/v1` |
| `LEXIGUARD_MODEL` | Model to use | `gpt-4o-mini` |

## 📋 Example Output

### Risk Dashboard

```
══════════════════════════════════════════════════════════════
  📊 RISK DASHBOARD
══════════════════════════════════════════════════════════════

Overall Risk: [████████░░░░░░░░░░░░] 42.3/100 (medium)

Category Breakdown:

  🔴 Compliance .................. [████████████░░░░░░░░] 65.2
      └─ Missing GDPR Art. 35 DPIA provisions
      └─ No CCPA opt-out mechanism
  🟠 Legal ....................... [█████████░░░░░░░░░░░] 48.7
      └─ Unlimited liability exposure
  🟡 Financial ................... [██████░░░░░░░░░░░░░░] 35.1
      └─ 10% annual price increase cap
  🟢 Operational ................. [████░░░░░░░░░░░░░░░░] 22.4
  ⚪ Data Security ............... [███░░░░░░░░░░░░░░░░░] 18.9

══════════════════════════════════════════════════════════════
  🔴 CRITICAL FINDINGS
══════════════════════════════════════════════════════════════
  🔴 Compliance: 65.2/100
     → Missing GDPR Art. 35 DPIA provisions
     → No CCPA opt-out mechanism
  ⚠️ Compliance Gap: GDPR Art. 35: Data Protection Impact Assessment

══════════════════════════════════════════════════════════════
  💡 TOP RECOMMENDATIONS
══════════════════════════════════════════════════════════════
  ⚠️ Compliance: Review and negotiate risk-reducing modifications
  [CRITICAL] Add provisions for: Data Protection Impact Assessment
```

### Clause Analysis

```
  [CRITICAL] liability              (Score: 78.3/100)
           → Propose a liability cap (e.g., 12 months of fees)
           → Negotiate exclusion of indirect/consequential damages

  [    HIGH] indemnification        (Score: 65.1/100)
           → Request mutual indemnification
           → Cap indemnification obligations

  [  MEDIUM] termination            (Score: 42.8/100)
           → Negotiate longer notice period
           → Request cure period before termination

  [     LOW] payment                (Score: 28.4/100)
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. Areas of interest:

- Additional regulation support (LGPD, PIPA, POPIA)
- Jurisdiction-specific clause patterns
- Integration with document parsing libraries (PDF, DOCX)
- Web UI and API server
- Test coverage

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

LexiGuard is an AI-assisted analysis tool and **does not constitute legal advice**. Always consult qualified legal counsel for binding legal decisions. The analysis provided is for informational purposes and should be used as a supplement to — not a replacement for — professional legal review.

---

<p align="center">
  Built with 🔒 by <a href="https://github.com/Bulubulu1230">Bulubulu1230</a>
  <br>
  <em>Making legal documents understandable for everyone</em>
</p>
