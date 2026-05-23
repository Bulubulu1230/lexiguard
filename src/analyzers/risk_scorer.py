"""Risk Scorer — Calculate comprehensive contract risk with category breakdown.

Aggregates risk signals from clause analysis and compliance checking
into a unified risk score with detailed breakdown by category.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class RiskCategory(str, Enum):
    """Categories of contractual risk."""
    FINANCIAL = "financial"
    LEGAL = "legal"
    COMPLIANCE = "compliance"
    OPERATIONAL = "operational"
    REPUTATIONAL = "reputational"
    DATA_SECURITY = "data_security"
    BUSINESS_CONTINUITY = "business_continuity"
    RELATIONSHIP = "relationship"
    INTELLECTUAL_PROPERTY = "intellectual_property"
    EMPLOYMENT = "employment"


class OverallRiskLevel(str, Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    NEGLIGIBLE = "negligible"


@dataclass
class CategoryRisk:
    """Risk assessment for a single category."""
    category: RiskCategory
    score: float  # 0-100
    level: OverallRiskLevel
    factors: list[str]
    contributing_clauses: list[str]  # clause IDs
    weight: float = 1.0


@dataclass
class RiskBreakdown:
    """Detailed risk breakdown across all categories."""
    categories: list[CategoryRisk]
    highest_risk_category: RiskCategory
    highest_risk_score: float
    average_score: float
    weighted_score: float
    trend: str  # "improving", "stable", "worsening", "unknown"


@dataclass
class RiskReport:
    """Complete risk scoring report."""
    overall_score: float  # 0-100
    overall_level: OverallRiskLevel
    breakdown: RiskBreakdown
    top_risks: list[dict]  # [{category, score, description}]
    critical_findings: list[str]
    recommendations: list[str]
    executive_summary: str


# Category weights for overall score calculation
DEFAULT_CATEGORY_WEIGHTS: dict[RiskCategory, float] = {
    RiskCategory.FINANCIAL: 1.5,
    RiskCategory.LEGAL: 1.3,
    RiskCategory.COMPLIANCE: 1.4,
    RiskCategory.OPERATIONAL: 1.0,
    RiskCategory.REPUTATIONAL: 0.8,
    RiskCategory.DATA_SECURITY: 1.2,
    RiskCategory.BUSINESS_CONTINUITY: 1.1,
    RiskCategory.RELATIONSHIP: 0.7,
    RiskCategory.INTELLECTUAL_PROPERTY: 1.0,
    RiskCategory.EMPLOYMENT: 0.9,
}

# Clause type → risk category mapping
CLAUSE_TO_CATEGORY: dict[str, list[RiskCategory]] = {
    "liability": [RiskCategory.FINANCIAL, RiskCategory.LEGAL],
    "indemnification": [RiskCategory.FINANCIAL, RiskCategory.LEGAL],
    "limitation": [RiskCategory.LEGAL],
    "payment": [RiskCategory.FINANCIAL],
    "termination": [RiskCategory.OPERATIONAL, RiskCategory.BUSINESS_CONTINUITY],
    "data_protection": [RiskCategory.COMPLIANCE, RiskCategory.DATA_SECURITY],
    "confidentiality": [RiskCategory.DATA_SECURITY, RiskCategory.REPUTATIONAL],
    "intellectual_property": [RiskCategory.INTELLECTUAL_PROPERTY],
    "non_compete": [RiskCategory.LEGAL, RiskCategory.EMPLOYMENT],
    "non_solicitation": [RiskCategory.LEGAL, RiskCategory.EMPLOYMENT],
    "warranty": [RiskCategory.LEGAL, RiskCategory.FINANCIAL],
    "force_majeure": [RiskCategory.BUSINESS_CONTINUITY],
    "dispute_resolution": [RiskCategory.LEGAL],
    "governing_law": [RiskCategory.LEGAL],
    "assignment": [RiskCategory.OPERATIONAL],
    "audit": [RiskCategory.COMPLIANCE],
    "compliance": [RiskCategory.COMPLIANCE],
    "insurance": [RiskCategory.FINANCIAL],
}


class RiskScorer:
    """Calculate comprehensive contract risk with category breakdown.

    Aggregates risk signals from clause-level analysis, compliance checks,
    and structural indicators into a unified risk profile.
    """

    def __init__(self, category_weights: Optional[dict[RiskCategory, float]] = None):
        self.weights = category_weights or DEFAULT_CATEGORY_WEIGHTS

    def score(
        self,
        clause_analyses: list[dict],
        compliance_score: Optional[float] = None,
        compliance_gaps: Optional[list[str]] = None,
    ) -> RiskReport:
        """Calculate overall risk from clause analyses and compliance data.

        Args:
            clause_analyses: List of clause analysis dicts with keys:
                clause_id, clause_type, risk_score, risk_indicators, risk_level
            compliance_score: Overall compliance score (0-100) from ComplianceChecker.
            compliance_gaps: List of critical compliance gap descriptions.

        Returns:
            RiskReport with full breakdown.
        """
        compliance_gaps = compliance_gaps or []

        # Build category risk assessments
        category_risks = self._build_category_risks(clause_analyses, compliance_score, compliance_gaps)

        # Calculate overall score
        weighted_score = self._calculate_weighted_score(category_risks)
        average_score = self._calculate_average_score(category_risks)
        overall_score = (weighted_score * 0.7 + average_score * 0.3)
        overall_level = self._score_to_level(overall_score)

        # Find highest risk category
        highest = max(category_risks, key=lambda c: c.score)

        breakdown = RiskBreakdown(
            categories=sorted(category_risks, key=lambda c: c.score, reverse=True),
            highest_risk_category=highest.category,
            highest_risk_score=highest.score,
            average_score=average_score,
            weighted_score=weighted_score,
            trend="unknown",  # Would need historical data
        )

        top_risks = self._identify_top_risks(category_risks)
        critical_findings = self._collect_critical_findings(category_risks, compliance_gaps)
        recommendations = self._generate_recommendations(category_risks, overall_level)
        summary = self._generate_executive_summary(overall_level, overall_score, top_risks, critical_findings)

        return RiskReport(
            overall_score=overall_score,
            overall_level=overall_level,
            breakdown=breakdown,
            top_risks=top_risks,
            critical_findings=critical_findings,
            recommendations=recommendations,
            executive_summary=summary,
        )

    def _build_category_risks(
        self,
        clause_analyses: list[dict],
        compliance_score: Optional[float],
        compliance_gaps: list[str],
    ) -> list[CategoryRisk]:
        """Build risk assessment for each category."""
        # Initialize category data
        category_data: dict[RiskCategory, dict] = {}
        for cat in RiskCategory:
            category_data[cat] = {
                "scores": [],
                "factors": [],
                "clause_ids": [],
            }

        # Aggregate clause-level risks into categories
        for analysis in clause_analyses:
            clause_type = analysis.get("clause_type", "general")
            risk_score = analysis.get("risk_score", 0)
            risk_indicators = analysis.get("risk_indicators", [])
            clause_id = analysis.get("clause_id", "unknown")

            categories = CLAUSE_TO_CATEGORY.get(clause_type, [RiskCategory.LEGAL])
            for cat in categories:
                category_data[cat]["scores"].append(risk_score)
                category_data[cat]["clause_ids"].append(clause_id)
                for indicator in risk_indicators:
                    if indicator not in category_data[cat]["factors"]:
                        category_data[cat]["factors"].append(indicator)

        # Add compliance score to compliance category
        if compliance_score is not None:
            compliance_risk = 100 - compliance_score
            category_data[RiskCategory.COMPLIANCE]["scores"].append(compliance_risk)
            for gap in compliance_gaps[:5]:
                category_data[RiskCategory.COMPLIANCE]["factors"].append(gap)

        # Build CategoryRisk objects
        category_risks: list[CategoryRisk] = []
        for cat, data in category_data.items():
            if not data["scores"]:
                continue

            avg_score = sum(data["scores"]) / len(data["scores"])
            # Apply severity bonus for many contributing clauses
            if len(data["scores"]) > 3:
                avg_score = min(avg_score * 1.15, 100)

            level = self._score_to_level(avg_score)
            weight = self.weights.get(cat, 1.0)

            category_risks.append(CategoryRisk(
                category=cat,
                score=round(avg_score, 1),
                level=level,
                factors=data["factors"][:10],
                contributing_clauses=list(set(data["clause_ids"]))[:20],
                weight=weight,
            ))

        return category_risks

    def _calculate_weighted_score(self, categories: list[CategoryRisk]) -> float:
        """Calculate weighted average risk score."""
        if not categories:
            return 0.0
        total_weight = sum(c.weight for c in categories)
        if total_weight == 0:
            return 0.0
        return sum(c.score * c.weight for c in categories) / total_weight

    def _calculate_average_score(self, categories: list[CategoryRisk]) -> float:
        """Calculate simple average risk score."""
        if not categories:
            return 0.0
        return sum(c.score for c in categories) / len(categories)

    def _score_to_level(self, score: float) -> OverallRiskLevel:
        """Convert a 0-100 score to a risk level."""
        if score >= 80:
            return OverallRiskLevel.CRITICAL
        elif score >= 60:
            return OverallRiskLevel.HIGH
        elif score >= 40:
            return OverallRiskLevel.MEDIUM
        elif score >= 20:
            return OverallRiskLevel.LOW
        return OverallRiskLevel.NEGLIGIBLE

    def _identify_top_risks(self, categories: list[CategoryRisk]) -> list[dict]:
        """Identify the top risk areas."""
        sorted_cats = sorted(categories, key=lambda c: c.score, reverse=True)
        top = []
        for cat in sorted_cats[:5]:
            top.append({
                "category": cat.category.value,
                "score": cat.score,
                "level": cat.level.value,
                "description": f"{cat.category.value.replace('_', ' ').title()}: {cat.score}/100 — "
                              f"{', '.join(cat.factors[:3])}" if cat.factors else f"{cat.category.value}: {cat.score}/100",
            })
        return top

    def _collect_critical_findings(self, categories: list[CategoryRisk], compliance_gaps: list[str]) -> list[str]:
        """Collect all critical findings."""
        findings: list[str] = []
        for cat in categories:
            if cat.level in (OverallRiskLevel.CRITICAL, OverallRiskLevel.HIGH):
                findings.append(f"🔴 {cat.category.value.replace('_', ' ').title()}: {cat.score}/100")
                for factor in cat.factors[:3]:
                    findings.append(f"   → {factor}")
        for gap in compliance_gaps[:5]:
            findings.append(f"⚠️ Compliance Gap: {gap}")
        return findings

    def _generate_recommendations(self, categories: list[CategoryRisk], overall_level: OverallRiskLevel) -> list[str]:
        """Generate risk-based recommendations."""
        recs: list[str] = []

        if overall_level in (OverallRiskLevel.CRITICAL, OverallRiskLevel.HIGH):
            recs.append("⛔ Do NOT sign without significant revisions and legal counsel review")

        for cat in sorted(categories, key=lambda c: c.score, reverse=True):
            if cat.level == OverallRiskLevel.CRITICAL:
                recs.append(f"🚨 {cat.category.value.replace('_', ' ').title()}: Immediate remediation required — "
                          f"negotiate protective terms before execution")
            elif cat.level == OverallRiskLevel.HIGH:
                recs.append(f"⚠️ {cat.category.value.replace('_', ' ').title()}: Review and negotiate risk-reducing modifications")

        if not recs:
            recs.append("✅ Document presents acceptable risk levels — proceed with standard review")

        return recs[:10]

    def _generate_executive_summary(
        self,
        level: OverallRiskLevel,
        score: float,
        top_risks: list[dict],
        critical_findings: list[str],
    ) -> str:
        """Generate a plain-language executive summary."""
        level_desc = {
            OverallRiskLevel.CRITICAL: "🔴 CRITICAL — Do not execute without major revisions",
            OverallRiskLevel.HIGH: "🟠 HIGH — Significant risks require negotiation",
            OverallRiskLevel.MEDIUM: "🟡 MEDIUM — Some concerns to address before signing",
            OverallRiskLevel.LOW: "🟢 LOW — Acceptable risk, standard review recommended",
            OverallRiskLevel.NEGLIGIBLE: "⚪ NEGLIGIBLE — Minimal risk, proceed with confidence",
        }

        lines = [
            f"Risk Level: {level_desc[level]}",
            f"Overall Risk Score: {score:.1f}/100",
        ]

        if top_risks:
            lines.append("Top Risk Areas:")
            for risk in top_risks[:3]:
                lines.append(f"  • {risk['description']}")

        if critical_findings:
            lines.append(f"Critical Findings: {len(critical_findings)} items require attention")

        return "\n".join(lines)
