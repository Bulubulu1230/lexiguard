#!/usr/bin/env python3
"""Example: Check a privacy policy with LexiGuard.

Demonstrates privacy policy analysis:
  1. Parse policy for data practices, user rights, liability
  2. Check compliance against GDPR, CCPA
  3. Risk scoring with category breakdown
  4. Generate plain-language privacy summary
"""

import asyncio
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.engines.lexiguard_engine import LexiGuardEngine, AnalysisConfig


SAMPLE_PRIVACY_POLICY = """
PRIVACY POLICY
Effective Date: March 1, 2024
Last Updated: January 10, 2025

Contact: privacy@cloudapp.example.com

1. INFORMATION WE COLLECT

We collect information you provide directly to us, including:
- Contact information (name, email address, phone number)
- Account credentials (username, password)
- Payment information (credit card number, billing address)
- Profile information (photo, job title, company name)

We automatically collect certain information when you use our services:
- Device information (IP address, browser type, operating system)
- Usage data (pages visited, features used, actions taken)
- Cookies and similar tracking technologies
- Location information (GPS, Wi-Fi triangulation)

We may collect information from third-party sources:
- Social media platforms (if you connect your account)
- Business partners and affiliates
- Public databases

2. HOW WE USE YOUR INFORMATION

We use your information to:
- Provide, maintain, and improve our services
- Process transactions and send related information
- Send technical notices, updates, and support messages
- Respond to your comments and questions
- Develop new products and services
- Monitor and analyze trends and usage
- Detect, investigate, and prevent fraudulent transactions
- Personalize your experience with targeted content

3. INFORMATION SHARING AND DISCLOSURE

We may share your personal information with:
- Service providers who perform services on our behalf
- Business partners with whom we jointly offer products
- Analytics providers (including Google Analytics)
- Advertising partners for targeted advertising
- Law enforcement when required by law
- In connection with a merger, acquisition, or sale of assets

We do not sell your personal information. However, we may share
information with advertising partners for targeted advertising
purposes, which may constitute a "sale" under certain state laws.

4. DATA RETENTION

We retain your personal information for as long as your account is
active or as needed to provide you services. We may retain certain
information as required by law or for legitimate business purposes.

5. YOUR RIGHTS AND CHOICES

You have the right to:
- Access, correct, or delete your personal information
- Opt out of receiving promotional communications
- Request a copy of your data in a portable format
- Restrict certain processing of your information
- Withdraw consent where processing is based on consent

California residents have additional rights under the CCPA:
- Right to know what personal information we collect
- Right to request deletion of personal information
- Right to opt out of the sale of personal information
- Right to non-discrimination for exercising your rights

To exercise your rights, contact us at privacy@cloudapp.example.com.
We will respond to your request within 45 days.

6. COOKIES AND TRACKING

We use cookies and similar technologies to:
- Remember your preferences and settings
- Understand how you use our services
- Provide targeted advertising
- Analyze the effectiveness of our marketing

You can control cookies through your browser settings. However,
disabling cookies may limit your ability to use certain features.

7. DATA SECURITY

We implement reasonable security measures to protect your personal
information. However, no method of transmission over the Internet
is 100% secure, and we cannot guarantee absolute security.

8. INTERNATIONAL DATA TRANSFERS

Your information may be transferred to and processed in countries
other than your country of residence. We use standard contractual
clauses to ensure adequate protection for international transfers.

9. CHILDREN'S PRIVACY

Our services are not directed to children under 16. We do not
knowingly collect personal information from children. If we learn
we have collected information from a child, we will delete it.

10. CHANGES TO THIS POLICY

We may modify this Privacy Policy at any time. If we make material
changes, we will notify you by email or through our services.
Your continued use of our services constitutes acceptance of
the updated policy.

11. LIMITATION OF LIABILITY

TO THE MAXIMUM EXTENT PERMITTED BY LAW, WE SHALL NOT BE LIABLE
FOR ANY INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL, OR PUNITIVE
DAMAGES ARISING FROM YOUR USE OF OUR SERVICES OR THIS PRIVACY POLICY.

YOU AGREE TO INDEMNIFY AND HOLD US HARMLESS FROM ANY CLAIMS ARISING
FROM YOUR USE OF OUR SERVICES.

12. DISPUTE RESOLUTION

Any disputes arising from this Privacy Policy shall be resolved
through binding arbitration. You waive your right to participate
in a class action lawsuit.
"""


async def main():
    """Run LexiGuard privacy policy analysis."""
    print("🔒 LexiGuard — Privacy Policy Analyzer")
    print("=" * 60)
    print("Analyzing: CloudApp Privacy Policy")
    print("=" * 60)

    config = AnalysisConfig(
        jurisdictions=["US", "EU"],
        regulations=["GDPR", "CCPA"],
        max_clause_depth=20,
        include_plain_language=True,
    )

    engine = LexiGuardEngine(config=config)

    print("\n⏳ Parsing privacy policy...")
    result = await engine.analyze_policy(
        text=SAMPLE_PRIVACY_POLICY,
        config=config,
    )

    # Display parsing results
    policy = result.parsed_policy
    print("\n" + "=" * 60)
    print("📄 POLICY PARSING RESULTS")
    print("=" * 60)
    print(f"Policy Type: {policy.policy_type.value}")
    print(f"Last Updated: {policy.last_updated}")
    print(f"Contact: {policy.contact_info}")
    print(f"Data Practices Found: {len(policy.data_practices)}")
    print(f"User Rights Found: {len(policy.user_rights)}")
    print(f"Liability Clauses Found: {len(policy.liability_clauses)}")
    print(f"Third-Party Disclosures: {len(policy.third_party_disclosures)}")
    print(f"Cookie References: {len(policy.cookie_usage)}")

    # Data practices
    if policy.data_practices:
        print("\n📊 Data Collection Practices:")
        for practice in policy.data_practices:
            sharing = "↗️ shared" if practice.shared_with_third_parties else "🔒 not shared"
            print(f"  • {practice.category.value}: {practice.description} ({sharing})")

    # User rights
    if policy.user_rights:
        print("\n👤 User Rights:")
        for right in policy.user_rights:
            print(f"  • {right.right_name}")

    # Liability warnings
    if policy.liability_clauses:
        print("\n🚨 Liability Clauses:")
        for liability in policy.liability_clauses:
            print(f"  • [{liability.severity.upper()}] {liability.clause_type}")

    # Risk dashboard
    print("\n" + result.risk_dashboard)

    # Compliance
    print("\n" + "=" * 60)
    print("📋 COMPLIANCE REPORT")
    print("=" * 60)
    print(result.compliance_report.summary)

    # Full summary
    print("\n" + "=" * 60)
    print("📊 FULL ANALYSIS SUMMARY")
    print("=" * 60)
    print(result.plain_language_summary)

    # Token usage
    usage = result.total_token_usage
    print(f"\n📈 Token Usage: {usage.total_tokens:,} tokens ({usage.requests} requests)")

    print("\n✅ Analysis complete!")


if __name__ == "__main__":
    asyncio.run(main())
