"""Compliance Checker — Check documents against major regulatory frameworks.

Supports: GDPR, CCPA, MiCA, DORA, SOX, and general consumer protection laws.
Performs gap analysis, identifies violations, and generates compliance reports.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class ComplianceStatus(str, Enum):
    COMPLIANT = "compliant"
    PARTIALLY_COMPLIANT = "partially_compliant"
    NON_COMPLIANT = "non_compliant"
    NOT_APPLICABLE = "not_applicable"
    REQUIRES_REVIEW = "requires_review"


class Severity(str, Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFORMATIONAL = "informational"


@dataclass
class RequirementCheck:
    """Result of checking a single regulatory requirement."""
    regulation: str
    article_or_section: str
    requirement: str
    status: ComplianceStatus
    severity: Severity
    finding: str
    remediation: Optional[str] = None
    evidence: list[str] = field(default_factory=list)


@dataclass
class ComplianceReport:
    """Full compliance check report."""
    document_type: str
    overall_status: ComplianceStatus
    regulations_checked: list[str]
    requirements: list[RequirementCheck]
    compliance_score: float  # 0-100
    critical_gaps: list[str]
    recommendations: list[str]
    summary: str


class ComplianceChecker:
    """Check legal documents against major regulatory frameworks.

    Performs automated gap analysis against GDPR, CCPA, MiCA, DORA,
    SOX, and general consumer protection requirements.
    """

    # ─── GDPR Requirements ───────────────────────────────────────────────
    GDPR_REQUIREMENTS: list[dict] = [
        {
            "article": "Art. 5(1)(a)",
            "requirement": "Lawfulness, fairness, and transparency",
            "keywords": ["lawful", "transparent", "consent", "legal basis"],
            "severity": "critical",
        },
        {
            "article": "Art. 5(1)(b)",
            "requirement": "Purpose limitation",
            "keywords": ["purpose", "specified", "explicit", "legitimate"],
            "severity": "high",
        },
        {
            "article": "Art. 5(1)(c)",
            "requirement": "Data minimisation",
            "keywords": ["minimise", "adequate", "relevant", "necessary"],
            "severity": "high",
        },
        {
            "article": "Art. 5(1)(d)",
            "requirement": "Accuracy",
            "keywords": ["accurate", "up-to-date", "rectification", "erase"],
            "severity": "medium",
        },
        {
            "article": "Art. 5(1)(e)",
            "requirement": "Storage limitation",
            "keywords": ["retain", "storage", "period", "deletion", "retention"],
            "severity": "high",
        },
        {
            "article": "Art. 6",
            "requirement": "Lawful basis for processing",
            "keywords": ["consent", "contract", "legal obligation", "vital interests", "public task", "legitimate interests"],
            "severity": "critical",
        },
        {
            "article": "Art. 7",
            "requirement": "Conditions for consent",
            "keywords": ["freely given", "specific", "informed", "unambiguous", "withdraw"],
            "severity": "critical",
        },
        {
            "article": "Art. 12-14",
            "requirement": "Transparent information and communication",
            "keywords": ["transparent", "clear", "plain language", "accessible"],
            "severity": "high",
        },
        {
            "article": "Art. 15",
            "requirement": "Right of access",
            "keywords": ["access", "copy", "confirm", "processing"],
            "severity": "high",
        },
        {
            "article": "Art. 17",
            "requirement": "Right to erasure (right to be forgotten)",
            "keywords": ["erasure", "delete", "right to be forgotten", "remove"],
            "severity": "high",
        },
        {
            "article": "Art. 20",
            "requirement": "Right to data portability",
            "keywords": ["portable", "portability", "transfer", "structured", "machine-readable"],
            "severity": "medium",
        },
        {
            "article": "Art. 25",
            "requirement": "Data protection by design and default",
            "keywords": ["by design", "by default", "privacy by design", "safeguards"],
            "severity": "medium",
        },
        {
            "article": "Art. 28",
            "requirement": "Processor obligations",
            "keywords": ["processor", "controller", "instructions", "sub-processor"],
            "severity": "high",
        },
        {
            "article": "Art. 33",
            "requirement": "Breach notification to supervisory authority (72 hours)",
            "keywords": ["breach", "notification", "72 hours", "supervisory authority"],
            "severity": "critical",
        },
        {
            "article": "Art. 35",
            "requirement": "Data Protection Impact Assessment",
            "keywords": ["impact assessment", "DPIA", "high risk", "assessment"],
            "severity": "high",
        },
        {
            "article": "Art. 44-49",
            "requirement": "International data transfers",
            "keywords": ["transfer", "third country", "adequacy", "standard contractual clauses", "binding corporate rules"],
            "severity": "critical",
        },
    ]

    # ─── CCPA Requirements ───────────────────────────────────────────────
    CCPA_REQUIREMENTS: list[dict] = [
        {
            "article": "§1798.100",
            "requirement": "Right to know what personal information is collected",
            "keywords": ["right to know", "categories", "personal information", "collected"],
            "severity": "critical",
        },
        {
            "article": "§1798.105",
            "requirement": "Right to delete personal information",
            "keywords": ["delete", "deletion", "right to delete"],
            "severity": "critical",
        },
        {
            "article": "§1798.106",
            "requirement": "Right to correct inaccurate personal information",
            "keywords": ["correct", "inaccurate", "rectification"],
            "severity": "high",
        },
        {
            "article": "§1798.110",
            "requirement": "Right to know what is sold/disclosed",
            "keywords": ["sold", "disclosed", "business purpose", "third party"],
            "severity": "critical",
        },
        {
            "article": "§1798.115",
            "requirement": "Right to opt out of sale",
            "keywords": ["opt out", "do not sell", "sale"],
            "severity": "critical",
        },
        {
            "article": "§1798.120",
            "requirement": "Right to non-discrimination",
            "keywords": ["non-discrimination", "discriminate", "deny", "charge different"],
            "severity": "high",
        },
        {
            "article": "§1798.125",
            "requirement": "Financial incentive disclosures",
            "keywords": ["incentive", "loyalty", "rewards", "differential pricing"],
            "severity": "medium",
        },
        {
            "article": "§1798.130",
            "requirement": "Notice at collection",
            "keywords": ["notice", "collection", "at or before"],
            "severity": "high",
        },
        {
            "article": "§1798.140",
            "requirement": "Definitions and scope",
            "keywords": ["consumer", "business", "personal information", "household"],
            "severity": "medium",
        },
    ]

    # ─── MiCA Requirements ───────────────────────────────────────────────
    MiCA_REQUIREMENTS: list[dict] = [
        {
            "article": "Art. 4-6",
            "requirement": "Authorization of crypto-asset service providers",
            "keywords": ["authorization", "crypto-asset", "service provider", "CASP"],
            "severity": "critical",
        },
        {
            "article": "Art. 6-15",
            "requirement": "White paper requirements for crypto-assets",
            "keywords": ["white paper", "crypto-asset", "issuer", "disclosure"],
            "severity": "high",
        },
        {
            "article": "Art. 16-22",
            "requirement": "Consumer protection for crypto-assets",
            "keywords": ["consumer", "withdrawal", "cooling-off", "right of withdrawal"],
            "severity": "high",
        },
        {
            "article": "Art. 68-72",
            "requirement": "Market abuse prevention",
            "keywords": ["market abuse", "insider trading", "market manipulation"],
            "severity": "high",
        },
        {
            "article": "Art. 94-96",
            "requirement": "Reserve assets for asset-referenced tokens",
            "keywords": ["reserve", "asset-referenced", "stablecoin", "backing"],
            "severity": "critical",
        },
    ]

    # ─── DORA Requirements ───────────────────────────────────────────────
    DORA_REQUIREMENTS: list[dict] = [
        {
            "article": "Art. 5-16",
            "requirement": "ICT risk management framework",
            "keywords": ["ICT risk", "risk management", "digital operational resilience"],
            "severity": "high",
        },
        {
            "article": "Art. 17-23",
            "requirement": "ICT-related incident management and reporting",
            "keywords": ["incident", "reporting", "classification", "notification"],
            "severity": "high",
        },
        {
            "article": "Art. 26-27",
            "requirement": "Digital operational resilience testing",
            "keywords": ["testing", "TLPT", "penetration", "resilience testing"],
            "severity": "medium",
        },
        {
            "article": "Art. 28-44",
            "requirement": "ICT third-party risk management",
            "keywords": ["third-party", "outsourcing", "concentration", "cloud"],
            "severity": "high",
        },
    ]

    # ─── SOX Requirements ────────────────────────────────────────────────
    SOX_REQUIREMENTS: list[dict] = [
        {
            "article": "§302",
            "requirement": "Corporate responsibility for financial reports",
            "keywords": ["financial reporting", "internal controls", "certification"],
            "severity": "critical",
        },
        {
            "article": "§404",
            "requirement": "Management assessment of internal controls",
            "keywords": ["internal controls", "assessment", "audit", "financial reporting"],
            "severity": "critical",
        },
        {
            "article": "§409",
            "requirement": "Real-time disclosure",
            "keywords": ["disclosure", "real-time", "material change"],
            "severity": "high",
        },
        {
            "article": "§802",
            "requirement": "Document retention and destruction",
            "keywords": ["retention", "destruction", "audit trail", "records"],
            "severity": "high",
        },
    ]

    # Consumer protection patterns
    CONSUMER_PROTECTION_PATTERNS: list[dict] = [
        {
            "law": "Consumer Rights Directive (EU)",
            "requirement": "Clear and comprehensible terms",
            "keywords": ["clear", "plain", "comprehensible", "understandable"],
            "severity": "high",
        },
        {
            "law": "FTC Act §5 (US)",
            "requirement": "Prohibition of unfair or deceptive practices",
            "keywords": ["deceptive", "unfair", "misleading", "false"],
            "severity": "critical",
        },
        {
            "law": "Unfair Contract Terms Act (UK)",
            "requirement": "Fair and balanced contract terms",
            "keywords": ["unfair", "unequal", "imbalanced", "excessive"],
            "severity": "high",
        },
    ]

    def __init__(self, regulations: Optional[list[str]] = None):
        """Initialize checker with regulations to apply.

        Args:
            regulations: List of regulation codes to check (e.g., ["GDPR", "CCPA"]).
                        Defaults to all supported regulations.
        """
        self.regulations = regulations or ["GDPR", "CCPA", "MiCA", "DORA", "SOX", "Consumer Protection"]

    def check(self, text: str, document_type: str = "contract") -> ComplianceReport:
        """Check document text against selected regulations.

        Args:
            text: Document text to check.
            document_type: Type of document (contract, privacy_policy, tos).

        Returns:
            ComplianceReport with all findings.
        """
        requirements: list[RequirementCheck] = []
        text_lower = text.lower()

        if "GDPR" in self.regulations:
            requirements.extend(self._check_gdpr(text_lower))
        if "CCPA" in self.regulations:
            requirements.extend(self._check_ccpa(text_lower))
        if "MiCA" in self.regulations:
            requirements.extend(self._check_mica(text_lower))
        if "DORA" in self.regulations:
            requirements.extend(self._check_dora(text_lower))
        if "SOX" in self.regulations:
            requirements.extend(self._check_sox(text_lower))
        if "Consumer Protection" in self.regulations:
            requirements.extend(self._check_consumer_protection(text_lower))

        # Calculate compliance score
        total = len(requirements)
        if total == 0:
            compliance_score = 100.0
        else:
            compliant = sum(
                1 for r in requirements
                if r.status in (ComplianceStatus.COMPLIANT, ComplianceStatus.NOT_APPLICABLE)
            )
            partial = sum(1 for r in requirements if r.status == ComplianceStatus.PARTIALLY_COMPLIANT)
            compliance_score = ((compliant + partial * 0.5) / total) * 100

        # Determine overall status
        critical_non_compliant = any(
            r.status == ComplianceStatus.NON_COMPLIANT and r.severity == Severity.CRITICAL
            for r in requirements
        )
        high_non_compliant = sum(
            1 for r in requirements
            if r.status == ComplianceStatus.NON_COMPLIANT and r.severity == Severity.HIGH
        )

        if critical_non_compliant:
            overall = ComplianceStatus.NON_COMPLIANT
        elif high_non_compliant >= 3:
            overall = ComplianceStatus.NON_COMPLIANT
        elif high_non_compliant >= 1 or compliance_score < 70:
            overall = ComplianceStatus.PARTIALLY_COMPLIANT
        else:
            overall = ComplianceStatus.COMPLIANT

        critical_gaps = [
            f"{r.regulation} {r.article_or_section}: {r.requirement}"
            for r in requirements
            if r.status == ComplianceStatus.NON_COMPLIANT and r.severity in (Severity.CRITICAL, Severity.HIGH)
        ]

        recommendations = self._generate_recommendations(requirements)

        summary = self._generate_summary(overall, compliance_score, critical_gaps, self.regulations)

        return ComplianceReport(
            document_type=document_type,
            overall_status=overall,
            regulations_checked=list(self.regulations),
            requirements=requirements,
            compliance_score=compliance_score,
            critical_gaps=critical_gaps,
            recommendations=recommendations,
            summary=summary,
        )

    def _check_gdpr(self, text: str) -> list[RequirementCheck]:
        """Check against GDPR requirements."""
        return self._check_requirements("GDPR", self.GDPR_REQUIREMENTS, text)

    def _check_ccpa(self, text: str) -> list[RequirementCheck]:
        """Check against CCPA requirements."""
        return self._check_requirements("CCPA", self.CCPA_REQUIREMENTS, text)

    def _check_mica(self, text: str) -> list[RequirementCheck]:
        """Check against MiCA requirements."""
        return self._check_requirements("MiCA", self.MiCA_REQUIREMENTS, text)

    def _check_dora(self, text: str) -> list[RequirementCheck]:
        """Check against DORA requirements."""
        return self._check_requirements("DORA", self.DORA_REQUIREMENTS, text)

    def _check_sox(self, text: str) -> list[RequirementCheck]:
        """Check against SOX requirements."""
        return self._check_requirements("SOX", self.SOX_REQUIREMENTS, text)

    def _check_consumer_protection(self, text: str) -> list[RequirementCheck]:
        """Check against consumer protection laws."""
        checks: list[RequirementCheck] = []
        for req in self.CONSUMER_PROTECTION_PATTERNS:
            keyword_hits = [k for k in req["keywords"] if k in text]
            if len(keyword_hits) >= 2:
                status = ComplianceStatus.COMPLIANT
            elif len(keyword_hits) == 1:
                status = ComplianceStatus.PARTIALLY_COMPLIANT
            else:
                status = ComplianceStatus.NON_COMPLIANT

            checks.append(RequirementCheck(
                regulation=req["law"],
                article_or_section=req.get("law", ""),
                requirement=req["requirement"],
                status=status,
                severity=Severity(req["severity"]),
                finding=f"Keywords found: {', '.join(keyword_hits)}" if keyword_hits else "No supporting language found",
                remediation=f"Add language addressing: {req['requirement']}" if status != ComplianceStatus.COMPLIANT else None,
                evidence=keyword_hits,
            ))
        return checks

    def _check_requirements(self, regulation: str, requirements: list[dict], text: str) -> list[RequirementCheck]:
        """Generic requirement checker against keyword lists."""
        checks: list[RequirementCheck] = []
        for req in requirements:
            keyword_hits = [k for k in req["keywords"] if k in text]
            hit_ratio = len(keyword_hits) / len(req["keywords"]) if req["keywords"] else 0

            if hit_ratio >= 0.5:
                status = ComplianceStatus.COMPLIANT
            elif hit_ratio >= 0.25:
                status = ComplianceStatus.PARTIALLY_COMPLIANT
            elif keyword_hits:
                status = ComplianceStatus.PARTIALLY_COMPLIANT
            else:
                status = ComplianceStatus.NON_COMPLIANT

            checks.append(RequirementCheck(
                regulation=regulation,
                article_or_section=req["article"],
                requirement=req["requirement"],
                status=status,
                severity=Severity(req["severity"]),
                finding=f"Matched {len(keyword_hits)}/{len(req['keywords'])} keywords: {', '.join(keyword_hits)}" if keyword_hits else "No matching language found",
                remediation=f"Add provisions for: {req['requirement']} (see {regulation} {req['article']})" if status == ComplianceStatus.NON_COMPLIANT else None,
                evidence=keyword_hits,
            ))
        return checks

    def _generate_recommendations(self, requirements: list[RequirementCheck]) -> list[str]:
        """Generate prioritized recommendations based on compliance gaps."""
        recs: list[str] = []
        # Sort by severity
        severity_order = {Severity.CRITICAL: 0, Severity.HIGH: 1, Severity.MEDIUM: 2, Severity.LOW: 3, Severity.INFORMATIONAL: 4}
        non_compliant = sorted(
            [r for r in requirements if r.status == ComplianceStatus.NON_COMPLIANT],
            key=lambda r: severity_order.get(r.severity, 5),
        )
        for r in non_compliant:
            if r.remediation:
                recs.append(f"[{r.severity.value.upper()}] {r.remediation}")
        return recs[:20]  # Top 20 recommendations

    def _generate_summary(self, status: ComplianceStatus, score: float, gaps: list[str], regs: list[str]) -> str:
        """Generate a human-readable compliance summary."""
        status_emoji = {
            ComplianceStatus.COMPLIANT: "✅",
            ComplianceStatus.PARTIALLY_COMPLIANT: "⚠️",
            ComplianceStatus.NON_COMPLIANT: "❌",
        }
        lines = [
            f"{status_emoji.get(status, '❓')} Compliance Status: {status.value.replace('_', ' ').title()}",
            f"Compliance Score: {score:.1f}/100",
            f"Regulations Checked: {', '.join(regs)}",
        ]
        if gaps:
            lines.append(f"Critical Gaps ({len(gaps)}):")
            for gap in gaps[:5]:
                lines.append(f"  • {gap}")
        return "\n".join(lines)
