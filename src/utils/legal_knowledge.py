"""Legal Knowledge Base — Reference data for regulatory analysis.

Contains structured reference data for major regulations (GDPR, CCPA,
MiCA, DORA, SOX), common clause patterns, jurisdiction-specific rules,
and legal terminology mappings.
"""

from typing import Optional


class LegalKnowledgeBase:
    """Reference knowledge for legal document analysis.

    Provides lookup functions for regulatory provisions, jurisdiction
    comparisons, clause sub-types, and enforcement patterns.
    """

    # ─── GDPR Articles Reference ─────────────────────────────────────────
    GDPR_ARTICLES: dict[str, dict] = {
        "Art. 5": {
            "title": "Principles relating to processing of personal data",
            "key_provisions": [
                "Lawfulness, fairness, transparency",
                "Purpose limitation",
                "Data minimisation",
                "Accuracy",
                "Storage limitation",
                "Integrity and confidentiality",
                "Accountability",
            ],
        },
        "Art. 6": {
            "title": "Lawfulness of processing",
            "key_provisions": [
                "Consent",
                "Contract performance",
                "Legal obligation",
                "Vital interests",
                "Public task",
                "Legitimate interests",
            ],
        },
        "Art. 7": {
            "title": "Conditions for consent",
            "key_provisions": [
                "Demonstrable consent",
                "Clear and plain language",
                "Distinct from other matters",
                "Right to withdraw",
            ],
        },
        "Art. 9": {
            "title": "Processing of special categories",
            "key_provisions": [
                "Racial/ethnic origin",
                "Political opinions",
                "Religious beliefs",
                "Trade union membership",
                "Genetic data",
                "Biometric data",
                "Health data",
                "Sex life/orientation",
            ],
        },
        "Art. 12-22": {
            "title": "Rights of the data subject",
            "key_provisions": [
                "Transparent information (Art. 12)",
                "Right of access (Art. 15)",
                "Right to rectification (Art. 16)",
                "Right to erasure (Art. 17)",
                "Right to restriction (Art. 18)",
                "Notification obligation (Art. 19)",
                "Right to data portability (Art. 20)",
                "Right to object (Art. 21)",
                "Automated decision-making (Art. 22)",
            ],
        },
        "Art. 25": {
            "title": "Data protection by design and by default",
            "key_provisions": [
                "Implement appropriate technical measures",
                "Implement appropriate organisational measures",
                "Process only necessary data by default",
            ],
        },
        "Art. 28": {
            "title": "Processor",
            "key_provisions": [
                "Written contract required",
                "Processor acts on controller instructions",
                "Confidentiality obligations",
                "Security measures",
                "Sub-processor restrictions",
                "Assist with data subject rights",
                "Delete or return data on completion",
            ],
        },
        "Art. 33": {
            "title": "Notification of a personal data breach",
            "key_provisions": [
                "Notify supervisory authority within 72 hours",
                "Document all breaches",
                "Notify data subjects if high risk",
            ],
        },
        "Art. 35": {
            "title": "Data protection impact assessment",
            "key_provisions": [
                "Required for high-risk processing",
                "Systematic evaluation/profiling",
                "Large-scale processing of special categories",
                "Consultation with supervisory authority",
            ],
        },
        "Art. 44-49": {
            "title": "Transfers to third countries",
            "key_provisions": [
                "Adequacy decisions",
                "Appropriate safeguards",
                "Standard contractual clauses",
                "Binding corporate rules",
                "Derogations for specific situations",
            ],
        },
    }

    # ─── CCPA Sections Reference ─────────────────────────────────────────
    CCPA_SECTIONS: dict[str, dict] = {
        "§1798.100": {
            "title": "Consumers' Right to Know",
            "key_provisions": [
                "Right to know what PI is collected",
                "Categories of PI collected",
                "Business/commercial purpose",
                "Categories of third parties",
            ],
        },
        "§1798.105": {
            "title": "Consumers' Right to Delete",
            "key_provisions": [
                "Right to request deletion",
                "Service provider obligations",
                "Exceptions to deletion",
            ],
        },
        "§1798.110": {
            "title": "Consumers' Right to Know — Categories",
            "key_provisions": [
                "Categories of PI collected",
                "Categories of PI sold",
                "Categories of PI disclosed",
            ],
        },
        "§1798.115": {
            "title": "Consumers' Right to Opt-Out of Sale",
            "key_provisions": [
                "Do Not Sell My Personal Information link",
                "Opt-out mechanism",
                "Third-party notification requirements",
            ],
        },
        "§1798.120": {
            "title": "Consumers' Right to Non-Discrimination",
            "key_provisions": [
                "Cannot deny goods/services",
                "Cannot charge different prices",
                "Cannot provide different quality level",
            ],
        },
        "§1798.125": {
            "title": "Consumers' Right to Non-Discrimination — Financial Incentives",
            "key_provisions": [
                "Financial incentive disclosures",
                "Loyalty program disclosures",
                "Opt-in consent for differential pricing",
            ],
        },
    }

    # ─── Common Clause Patterns ──────────────────────────────────────────
    CLAUSE_PATTERNS: dict[str, dict] = {
        "liability": {
            "sub_types": ["limitation_of_liability", "exclusion_of_liability", "aggregate_cap", "carve-outs"],
            "standard_terms": "Liability typically capped at 12 months of fees paid",
            "red_flags": ["unlimited liability", "no cap", "all damages including indirect"],
            "market_standard": "Cap at 1-2x contract value; exclude consequential damages",
        },
        "indemnification": {
            "sub_types": ["mutual", "one-way", "third-party claims", "IP indemnification"],
            "standard_terms": "Mutual indemnification for third-party claims",
            "red_flags": ["one-sided indemnification", "no cap", "broad scope"],
            "market_standard": "Mutual, capped, with carve-outs for gross negligence/willful misconduct",
        },
        "termination": {
            "sub_types": ["for_convenience", "for_cause", "automatic_renewal", "notice_period"],
            "standard_terms": "30-day notice for convenience, immediate for material breach with cure period",
            "red_flags": ["immediate termination without cause", "no cure period", "auto-renewal without notice"],
            "market_standard": "30-90 day notice; cure period of 30 days; written notice required",
        },
        "data_protection": {
            "sub_types": ["data_processing", "cross_border_transfer", "breach_notification", "data_retention"],
            "standard_terms": "GDPR-compliant data processing agreement",
            "red_flags": ["no breach notification timeline", "unrestricted data sharing", "no retention limits"],
            "market_standard": "72-hour breach notification; data minimization; specific retention periods",
        },
        "confidentiality": {
            "sub_types": ["mutual", "one-way", "exceptions", "duration"],
            "standard_terms": "Mutual confidentiality with standard exceptions (public knowledge, independent development)",
            "red_flags": ["perpetual confidentiality", "no exceptions", "broad definition of confidential info"],
            "market_standard": "2-5 year term; standard exceptions; return/destroy on termination",
        },
        "non_compete": {
            "sub_types": ["employment", "sale_of_business", "geographic", "temporal"],
            "standard_terms": "Limited scope, duration, and geographic area",
            "red_flags": ["unlimited scope", "excessive duration", "broad geographic area"],
            "market_standard": "6-24 months; specific geographic area; limited to direct competition",
        },
        "dispute_resolution": {
            "sub_types": ["arbitration", "mediation", "litigation", "escalation"],
            "standard_terms": "Escalation: negotiation → mediation → arbitration",
            "red_flags": ["mandatory arbitration with class action waiver", "one-sided forum selection"],
            "market_standard": "Mutual forum selection; arbitration for disputes above threshold",
        },
        "intellectual_property": {
            "sub_types": ["assignment", "license", "ownership", "work_for_hire", "background_ip"],
            "standard_terms": "Each party retains ownership of pre-existing IP; assignment of work product",
            "red_flags": ["broad IP assignment", "perpetual license", "no carve-outs for pre-existing IP"],
            "market_standard": "Narrow assignment with carve-outs; license for pre-existing IP",
        },
        "warranty": {
            "sub_types": ["express", "implied", "disclaimer", "fitness_for_purpose"],
            "standard_terms": "Limited express warranties; disclaimer of implied warranties to extent permitted",
            "red_flags": ["all warranties disclaimed", "no warranty of authority", "as-is without limitation"],
            "market_standard": "Express warranties for performance; disclaimer of implied warranties",
        },
        "force_majeure": {
            "sub_types": ["defined_events", "catch_all", "notice_requirement", "termination_right"],
            "standard_terms": "Defined events + catch-all; notice requirement; termination after extended delay",
            "red_flags": ["unlimited duration", "no termination right", "vague trigger events"],
            "market_standard": "30-90 day notice; termination right after 90-180 days; defined event list",
        },
        "payment": {
            "sub_types": ["fixed_fee", "variable", "milestone", "subscription", "late_payment"],
            "standard_terms": "Net 30 payment terms; interest on late payments",
            "red_flags": ["unlimited price increases", "no refund policy", "acceleration clauses"],
            "market_standard": "Net 30-45; capped annual increases (3-5%); clear refund terms",
        },
    }

    # ─── Jurisdiction Rules ──────────────────────────────────────────────
    JURISDICTION_RULES: dict[str, dict[str, str]] = {
        "US": {
            "liability": "Liability caps generally enforceable; consequential damage exclusions upheld",
            "non_compete": "Varies by state; California bans most non-competes; FTC proposing nationwide ban",
            "data_protection": "Sector-specific (HIPAA, GLBA) + state laws (CCPA, VCDPA, CPA)",
            "arbitration": "Federal Arbitration Act strongly favors arbitration enforcement",
            "termination": "At-will employment default; contract terms govern commercial agreements",
        },
        "EU": {
            "liability": "Consumer protection limits liability exclusions; unfair terms directives apply",
            "non_compete": "Must be limited in scope, duration, and geography; consideration required",
            "data_protection": "GDPR applies uniformly; strict consent requirements; cross-border transfer rules",
            "arbitration": "Enforceable but consumer arbitration subject to additional protections",
            "termination": "Employee protections; notice periods mandated; commercial terms more flexible",
        },
        "UK": {
            "liability": "Unfair Contract Terms Act limits exclusion clauses; reasonableness test",
            "non_compete": "Must protect legitimate business interests; restraint of trade doctrine",
            "data_protection": "UK GDPR (post-Brexit); largely mirrors EU GDPR",
            "arbitration": "Arbitration Act 1996; generally pro-enforcement",
            "termination": "Statutory notice periods for employment; contractual for commercial",
        },
        "APAC": {
            "liability": "Varies significantly by country; China, Japan, Singapore have different approaches",
            "non_compete": "Generally enforceable with limitations; China requires compensation",
            "data_protection": "China PIAP, Japan APPI, Singapore PDPA — each with unique requirements",
            "arbitration": "Singapore and Hong Kong are arbitration-friendly; China requires CIETAC/BIAC",
            "termination": "Labor protections in most jurisdictions; commercial terms more flexible",
        },
    }

    def get_subtypes(self, clause_type: str) -> list[str]:
        """Get known sub-types for a clause type."""
        pattern = self.CLAUSE_PATTERNS.get(clause_type, {})
        return pattern.get("sub_types", [])

    def get_applicable_frameworks(self, clause_type: str) -> list[str]:
        """Get legal frameworks applicable to a clause type."""
        base_frameworks = ["Contract Law", "Common Law / Civil Law"]
        if clause_type == "data_protection":
            base_frameworks.extend(["GDPR", "CCPA", "Privacy Laws"])
        elif clause_type == "non_compete":
            base_frameworks.extend(["Employment Law", "Competition Law", "Restraint of Trade"])
        elif clause_type == "intellectual_property":
            base_frameworks.extend(["Copyright Act", "Patent Law", "Trade Secrets Act"])
        elif clause_type in ("liability", "indemnification", "limitation"):
            base_frameworks.extend(["Tort Law", "Consumer Protection", "Unfair Terms"])
        return base_frameworks

    def get_relevant_articles(self, clause_type: str) -> list[str]:
        """Get relevant regulatory articles for a clause type."""
        article_map = {
            "data_protection": ["GDPR Art. 5-7", "GDPR Art. 25", "GDPR Art. 28", "CCPA §1798.100-140"],
            "confidentiality": ["Trade Secrets Directive", "NDA common law"],
            "liability": ["UCTA (UK)", "Consumer Rights Directive (EU)"],
            "non_compete": ["Employment Law Art/§ (jurisdiction-specific)"],
            "intellectual_property": ["Copyright Directive", "Patent Cooperation Treaty"],
        }
        return article_map.get(clause_type, [])

    def get_applicable_regulations(self, clause_type: str) -> list[str]:
        """Get regulations that apply to a specific clause type."""
        reg_map = {
            "data_protection": ["GDPR", "CCPA", "LGPD", "PIPA"],
            "payment": ["SOX", "PSD2", "Consumer Credit Act"],
            "confidentiality": ["Trade Secrets Directive", "Defend Trade Secrets Act"],
            "liability": ["Consumer Rights Directive", "UCTA", "UCC"],
            "non_compete": ["Employment Law", "Competition/Antitrust Law"],
            "compliance": ["Industry-specific regulations"],
        }
        return reg_map.get(clause_type, ["General Contract Law"])

    def compare_jurisdiction(self, clause_type: str, jurisdiction: str) -> str:
        """Compare clause treatment across jurisdictions."""
        jx_rules = self.JURISDICTION_RULES.get(jurisdiction, {})
        return jx_rules.get(clause_type, f"Standard {clause_type} rules apply in {jurisdiction}")

    def get_market_standard(self, clause_type: str) -> str:
        """Get market standard terms for a clause type."""
        pattern = self.CLAUSE_PATTERNS.get(clause_type, {})
        return pattern.get("market_standard", "No specific market standard available")

    def get_red_flags(self, clause_type: str) -> list[str]:
        """Get red flag indicators for a clause type."""
        pattern = self.CLAUSE_PATTERNS.get(clause_type, {})
        return pattern.get("red_flags", [])

    def get_gdpr_article(self, article: str) -> Optional[dict]:
        """Look up a specific GDPR article."""
        return self.GDPR_ARTICLES.get(article)

    def get_ccpa_section(self, section: str) -> Optional[dict]:
        """Look up a specific CCPA section."""
        return self.CCPA_SECTIONS.get(section)
