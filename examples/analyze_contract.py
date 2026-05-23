#!/usr/bin/env python3
"""Example: Analyze a SaaS contract with LexiGuard.

Demonstrates the full analysis pipeline:
  1. Parse contract into clauses
  2. Deep clause analysis with 12-step reasoning
  3. Compliance checking (GDPR, CCPA)
  4. Risk scoring with category breakdown
  5. Plain-language summary generation
"""

import asyncio
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.engines.lexiguard_engine import LexiGuardEngine, AnalysisConfig


SAMPLE_SAAS_CONTRACT = """
MASTER SUBSCRIPTION AGREEMENT

This Master Subscription Agreement ("Agreement") is entered into as of January 15, 2025
("Effective Date") by and between CloudTech Solutions Inc., a Delaware corporation ("Provider")
and DataDriven Corp., a California corporation ("Customer").

1. DEFINITIONS

"Service" means the cloud-based analytics platform provided by Provider, including all
updates, modifications, and enhancements thereto.
"Subscription Term" means the period during which Customer has access to the Service,
as specified in the applicable Order Form.

2. SUBSCRIPTION AND ACCESS

2.1 Provider grants Customer a non-exclusive, non-transferable right to access and use
the Service during the Subscription Term, solely for Customer's internal business purposes.

2.2 Customer shall not: (a) sublicense, sell, resell, or transfer access to the Service;
(b) use the Service for any unlawful purpose; (c) reverse engineer, decompile, or
disassemble any aspect of the Service; (d) use the Service to build a competing product.

3. FEES AND PAYMENT

3.1 Customer shall pay all fees specified in the Order Form. Fees are non-refundable
except as expressly provided herein. Provider reserves the right to increase fees by
up to 10% annually upon 60 days' notice.

3.2 Late payments shall accrue interest at the rate of 1.5% per month or the maximum
rate permitted by law, whichever is less.

4. DATA PROTECTION AND PRIVACY

4.1 Provider shall process personal data on behalf of Customer in accordance with
applicable data protection laws, including GDPR and CCPA.

4.2 Provider shall implement appropriate technical and organizational measures to
protect personal data against unauthorized access, loss, or alteration.

4.3 Provider shall notify Customer of any data breach within 72 hours of discovery.

4.4 Upon termination, Provider shall, at Customer's election, return or destroy all
personal data within 30 days.

5. CONFIDENTIALITY

5.1 Each party agrees to hold the other party's Confidential Information in strict
confidence and not to disclose such information to any third party without prior
written consent.

5.2 This obligation shall survive termination of this Agreement for a period of
five (5) years.

6. INTELLECTUAL PROPERTY

6.1 Provider retains all right, title, and interest in and to the Service, including
all intellectual property rights therein.

6.2 Customer retains all right, title, and interest in Customer's data. Customer
grants Provider a limited license to use Customer's data solely to provide the Service.

7. WARRANTIES AND DISCLAIMERS

7.1 Provider warrants that the Service will perform materially in accordance with
the documentation during the Subscription Term.

7.2 EXCEPT AS EXPRESSLY SET FORTH HEREIN, THE SERVICE IS PROVIDED "AS IS" WITHOUT
WARRANTY OF ANY KIND. PROVIDER DISCLAIMS ALL OTHER WARRANTIES, WHETHER EXPRESS,
IMPLIED, OR STATUTORY.

8. LIMITATION OF LIABILITY

8.1 IN NO EVENT SHALL EITHER PARTY BE LIABLE FOR ANY INDIRECT, INCIDENTAL, SPECIAL,
CONSEQUENTIAL, OR PUNITIVE DAMAGES, INCLUDING LOSS OF PROFITS, DATA, OR BUSINESS
OPPORTUNITIES.

8.2 PROVIDER'S TOTAL AGGREGATE LIABILITY SHALL NOT EXCEED THE FEES PAID BY CUSTOMER
DURING THE TWELVE (12) MONTHS PRECEDING THE CLAIM.

9. INDEMNIFICATION

9.1 Customer shall indemnify, defend, and hold harmless Provider from any third-party
claims arising from Customer's use of the Service in violation of this Agreement.

10. TERM AND TERMINATION

10.1 This Agreement shall commence on the Effective Date and continue for an initial
term of two (2) years. Thereafter, this Agreement shall automatically renew for
successive one-year terms unless either party provides written notice of non-renewal
at least 90 days prior to the end of the then-current term.

10.2 Either party may terminate this Agreement for material breach if such breach
remains uncured for thirty (30) days following written notice.

10.3 Provider may immediately suspend or terminate Customer's access for non-payment
or violation of acceptable use policies.

11. DISPUTE RESOLUTION

11.1 Any dispute arising under this Agreement shall be resolved through binding
arbitration administered by the American Arbitration Association in San Francisco,
California. The parties hereby waive any right to a jury trial or to participate
in a class action.

12. GOVERNING LAW

12.1 This Agreement shall be governed by the laws of the State of Delaware, without
regard to its conflict of laws provisions.

13. FORCE MAJEURE

13.1 Neither party shall be liable for delays caused by events beyond its reasonable
control, including natural disasters, war, pandemic, or government actions, provided
that the affected party gives prompt notice and uses reasonable efforts to mitigate.

14. GENERAL PROVISIONS

14.1 This Agreement constitutes the entire agreement between the parties and supersedes
all prior agreements relating to the subject matter herein.

14.2 This Agreement may not be amended except by written instrument signed by both parties.

IN WITNESS WHEREOF, the parties have executed this Agreement as of the Effective Date.
"""


async def main():
    """Run the full LexiGuard analysis pipeline on a SaaS contract."""
    print("🔒 LexiGuard — Legal Document Analyzer")
    print("=" * 60)
    print("Analyzing: SaaS Master Subscription Agreement")
    print("=" * 60)

    # Configure analysis
    config = AnalysisConfig(
        jurisdictions=["US", "EU"],
        regulations=["GDPR", "CCPA"],
        max_clause_depth=20,
        include_plain_language=True,
    )

    # Initialize engine
    engine = LexiGuardEngine(config=config)

    # Run analysis
    print("\n⏳ Parsing and analyzing contract...")
    result = await engine.analyze_contract(
        text=SAMPLE_SAAS_CONTRACT,
        title="Master Subscription Agreement",
        config=config,
    )

    # Display results
    print("\n" + "=" * 60)
    print("📄 CONTRACT PARSING RESULTS")
    print("=" * 60)
    print(f"Clauses Found: {result.parsed_contract.section_count}")
    print(f"Contract Type: {result.parsed_contract.metadata.contract_type}")
    print(f"Parties: {', '.join(result.parsed_contract.metadata.parties)}")
    print(f"Effective Date: {result.parsed_contract.metadata.effective_date}")
    print(f"Risk Clauses Detected: {result.parsed_contract.risk_clause_count}")

    print("\n" + result.risk_dashboard)

    print("\n" + "=" * 60)
    print("📋 CLAUSE-BY-CLAUSE ANALYSIS")
    print("=" * 60)
    for analysis in result.clause_analyses:
        print(f"\n  [{analysis.overall_risk.value.upper():>8s}] "
              f"{analysis.clause.clause_type.value:<25s} "
              f"(Score: {analysis.risk_score:.1f}/100)")
        if analysis.negotiation_points:
            for point in analysis.negotiation_points[:2]:
                print(f"           → {point}")

    print("\n" + "=" * 60)
    print("📋 COMPLIANCE REPORT")
    print("=" * 60)
    print(result.compliance_report.summary)
    if result.compliance_report.recommendations:
        print("\nRecommendations:")
        for rec in result.compliance_report.recommendations[:5]:
            print(f"  • {rec}")

    print("\n" + "=" * 60)
    print("📊 PLAIN-LANGUAGE SUMMARY")
    print("=" * 60)
    print(result.plain_language_summary)

    print("\n" + "=" * 60)
    print("📈 TOKEN USAGE")
    print("=" * 60)
    usage = result.total_token_usage
    print(f"  Prompt Tokens: {usage.prompt_tokens:,}")
    print(f"  Completion Tokens: {usage.completion_tokens:,}")
    print(f"  Total Tokens: {usage.total_tokens:,}")
    print(f"  API Requests: {usage.requests}")
    print(f"  Estimated Cost: ${usage.estimated_cost_usd:.4f}")
    print(f"  Processing Time: {result.processing_time_seconds:.2f}s")
    print(f"  Clauses Analyzed: {result.clauses_analyzed}")
    print(f"  Clauses Skipped: {result.clauses_skipped}")

    print("\n✅ Analysis complete!")


if __name__ == "__main__":
    asyncio.run(main())
