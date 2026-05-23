"""Clause Analyzer — Deep analysis of individual legal clauses.

Implements a 12-step reasoning chain for comprehensive clause analysis:
1. Clause Classification — Identify clause type and sub-type
2. Legal Basis — Map to applicable legal frameworks
3. Risk Assessment — Evaluate inherent risk level
4. Jurisdiction Comparison — Compare across jurisdictions
5. Ambiguity Detection — Identify vague or ambiguous language
6. Enforcement Likelihood — Estimate enforceability
7. Negotiation Leverage — Suggest negotiation points
8. Cross-Reference Regulations — Check regulatory alignment
9. Financial Exposure — Estimate financial risk
10. Remediation — Suggest protective modifications
11. Confidence Scoring — Rate analysis confidence
12. Executive Summary — Plain-language summary
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional

from ..parsers.contract_parser import Clause, ClauseType
from ..utils.ai_client import AIClient, TokenUsage
from ..utils.legal_knowledge import LegalKnowledgeBase


class RiskLevel(str, Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    NEGLIGIBLE = "negligible"


class EnforcementLikelihood(str, Enum):
    VERY_LIKELY = "very_likely"
    LIKELY = "likely"
    UNCERTAIN = "uncertain"
    UNLIKELY = "unlikely"
    VERY_UNLIKELY = "very_unlikely"


@dataclass
class StepResult:
    """Result of a single reasoning step."""
    step_number: int
    step_name: str
    finding: str
    risk_contribution: float = 0.0  # 0.0 to 1.0
    confidence: float = 0.0  # 0.0 to 1.0
    details: dict = field(default_factory=dict)


@dataclass
class ClauseAnalysis:
    """Complete analysis of a single clause."""
    clause: Clause
    steps: list[StepResult]
    overall_risk: RiskLevel
    risk_score: float  # 0-100
    enforcement: EnforcementLikelihood
    negotiation_points: list[str]
    remediation_suggestions: list[str]
    plain_language_summary: str
    confidence: float
    token_usage: TokenUsage


class ClauseAnalyzer:
    """Deep analysis engine for individual legal clauses.

    Uses a 12-step reasoning chain to produce comprehensive analysis
    of each clause's legal implications, risk level, and actionable
    recommendations.
    """

    def __init__(self, ai_client: Optional[AIClient] = None):
        self.ai = ai_client or AIClient()
        self.kb = LegalKnowledgeBase()

    async def analyze(self, clause: Clause, jurisdictions: Optional[list[str]] = None) -> ClauseAnalysis:
        """Run the full 12-step analysis chain on a clause.

        Args:
            clause: The parsed clause to analyze.
            jurisdictions: Jurisdictions to check (default: ["US", "EU"]).

        Returns:
            ClauseAnalysis with all 12 reasoning steps completed.
        """
        jurisdictions = jurisdictions or ["US", "EU"]
        total_usage = TokenUsage()
        steps: list[StepResult] = []

        # Step 1: Clause Classification
        step1 = await self._step_classify(clause)
        steps.append(step1)
        total_usage += step1.details.get("token_usage", TokenUsage())

        # Step 2: Legal Basis
        step2 = await self._step_legal_basis(clause)
        steps.append(step2)
        total_usage += step2.details.get("token_usage", TokenUsage())

        # Step 3: Risk Assessment
        step3 = await self._step_risk_assessment(clause, step1, step2)
        steps.append(step3)

        # Step 4: Jurisdiction Comparison
        step4 = await self._step_jurisdiction_comparison(clause, jurisdictions)
        steps.append(step4)
        total_usage += step4.details.get("token_usage", TokenUsage())

        # Step 5: Ambiguity Detection
        step5 = await self._step_ambiguity_detection(clause)
        steps.append(step5)
        total_usage += step5.details.get("token_usage", TokenUsage())

        # Step 6: Enforcement Likelihood
        step6 = await self._step_enforcement_likelihood(clause, jurisdictions)
        steps.append(step6)
        total_usage += step6.details.get("token_usage", TokenUsage())

        # Step 7: Negotiation Leverage
        step7 = await self._step_negotiation_leverage(clause, step3)
        steps.append(step7)
        total_usage += step7.details.get("token_usage", TokenUsage())

        # Step 8: Cross-Reference Regulations
        step8 = await self._step_regulatory_crossref(clause)
        steps.append(step8)
        total_usage += step8.details.get("token_usage", TokenUsage())

        # Step 9: Financial Exposure
        step9 = await self._step_financial_exposure(clause)
        steps.append(step9)
        total_usage += step9.details.get("token_usage", TokenUsage())

        # Step 10: Remediation
        step10 = await self._step_remediation(clause, steps)
        steps.append(step10)
        total_usage += step10.details.get("token_usage", TokenUsage())

        # Step 11: Confidence Scoring
        step11 = self._step_confidence_scoring(steps)
        steps.append(step11)

        # Step 12: Executive Summary
        step12 = await self._step_executive_summary(clause, steps)
        steps.append(step12)
        total_usage += step12.details.get("token_usage", TokenUsage())

        # Aggregate results
        risk_score = self._calculate_risk_score(steps)
        overall_risk = self._score_to_risk_level(risk_score)
        enforcement = self._derive_enforcement(step6)
        negotiation_points = self._extract_negotiation_points(step7)
        remediation = self._extract_remediation(step10)
        confidence = step11.confidence

        return ClauseAnalysis(
            clause=clause,
            steps=steps,
            overall_risk=overall_risk,
            risk_score=risk_score,
            enforcement=enforcement,
            negotiation_points=negotiation_points,
            remediation_suggestions=remediation,
            plain_language_summary=step12.finding,
            confidence=confidence,
            token_usage=total_usage,
        )

    async def _step_classify(self, clause: Clause) -> StepResult:
        """Step 1: Classify the clause type and sub-type."""
        sub_types = self.kb.get_subtypes(clause.clause_type.value)
        return StepResult(
            step_number=1,
            step_name="Clause Classification",
            finding=f"Primary type: {clause.clause_type.value}. "
                    f"Identified sub-types: {', '.join(sub_types) if sub_types else 'none detected'}.",
            risk_contribution=0.0,
            confidence=0.85,
            details={"clause_type": clause.clause_type.value, "sub_types": sub_types},
        )

    async def _step_legal_basis(self, clause: Clause) -> StepResult:
        """Step 2: Map clause to applicable legal frameworks."""
        frameworks = self.kb.get_applicable_frameworks(clause.clause_type.value)
        articles = self.kb.get_relevant_articles(clause.clause_type.value)
        return StepResult(
            step_number=2,
            step_name="Legal Basis",
            finding=f"Applicable frameworks: {', '.join(frameworks)}. "
                    f"Relevant provisions: {', '.join(articles) if articles else 'general contract law'}.",
            risk_contribution=0.0,
            confidence=0.80,
            details={"frameworks": frameworks, "articles": articles},
        )

    async def _step_risk_assessment(self, clause: Clause, step1: StepResult, step2: StepResult) -> StepResult:
        """Step 3: Evaluate the inherent risk level of the clause."""
        base_risk = 0.3
        # Adjust based on risk indicators detected during parsing
        risk_boost = min(len(clause.risk_indicators) * 0.1, 0.5)
        # Adjust based on clause type
        high_risk_types = {
            ClauseType.LIABILITY, ClauseType.INDEMNIFICATION,
            ClauseType.TERMINATION, ClauseType.NON_COMPETE,
            ClauseType.LIMITATION,
        }
        if clause.clause_type in high_risk_types:
            risk_boost += 0.2

        risk_score = min(base_risk + risk_boost, 1.0)

        return StepResult(
            step_number=3,
            step_name="Risk Assessment",
            finding=f"Risk indicators found: {len(clause.risk_indicators)}. "
                    f"{'High-risk clause type.' if clause.clause_type in high_risk_types else 'Standard clause type.'} "
                    f"Risk contribution: {risk_score:.0%}.",
            risk_contribution=risk_score,
            confidence=0.75,
            details={"risk_indicators": clause.risk_indicators, "risk_score": risk_score},
        )

    async def _step_jurisdiction_comparison(self, clause: Clause, jurisdictions: list[str]) -> StepResult:
        """Step 4: Compare clause treatment across jurisdictions."""
        comparisons: dict[str, str] = {}
        for jx in jurisdictions:
            comparison = self.kb.compare_jurisdiction(clause.clause_type.value, jx)
            comparisons[jx] = comparison

        conflicts = sum(1 for v in comparisons.values() if "conflict" in v.lower() or "prohibited" in v.lower())

        return StepResult(
            step_number=4,
            step_name="Jurisdiction Comparison",
            finding=f"Checked {len(jurisdictions)} jurisdictions. "
                    f"{'Potential conflicts detected.' if conflicts else 'No major cross-jurisdiction conflicts.'} "
                    + "; ".join(f"{k}: {v}" for k, v in comparisons.items()),
            risk_contribution=conflicts * 0.15,
            confidence=0.70,
            details={"comparisons": comparisons, "conflict_count": conflicts},
        )

    async def _step_ambiguity_detection(self, clause: Clause) -> StepResult:
        """Step 5: Identify vague or ambiguous language in the clause."""
        ambiguous_terms = [
            "reasonable", "material", "substantial", "significant",
            "appropriate", "adequate", "satisfactory", "best efforts",
            "commercially reasonable", "in good faith", "as needed",
            "from time to time", "where practicable", "to the extent",
        ]
        found = [t for t in ambiguous_terms if t.lower() in clause.text.lower()]
        ambiguity_score = min(len(found) * 0.1, 0.8)

        return StepResult(
            step_number=5,
            step_name="Ambiguity Detection",
            finding=f"Ambiguous terms found: {', '.join(found) if found else 'none'}. "
                    f"Ambiguity level: {'high' if ambiguity_score > 0.5 else 'medium' if ambiguity_score > 0.2 else 'low'}.",
            risk_contribution=ambiguity_score,
            confidence=0.65,
            details={"ambiguous_terms": found, "ambiguity_score": ambiguity_score},
        )

    async def _step_enforcement_likelihood(self, clause: Clause, jurisdictions: list[str]) -> StepResult:
        """Step 6: Estimate the likelihood this clause would be enforced."""
        enforceability_factors = {
            "has_consideration": True,  # Simplified
            "clear_terms": len(clause.key_terms) > 0,
            "not_unconscionable": "unconscionable" not in clause.text.lower(),
            "meets_statute_of_frauds": clause.clause_type.value in ("payment", "term", "obligations"),
        }
        score = sum(enforceability_factors.values()) / len(enforceability_factors)

        return StepResult(
            step_number=6,
            step_name="Enforcement Likelihood",
            finding=f"Enforceability factors: {sum(enforceability_factors.values())}/{len(enforceability_factors)} met. "
                    f"Estimated enforceability: {score:.0%}.",
            risk_contribution=1.0 - score if score < 0.5 else 0.0,
            confidence=0.60,
            details={"factors": enforceability_factors, "score": score},
        )

    async def _step_negotiation_leverage(self, clause: Clause, risk_step: StepResult) -> StepResult:
        """Step 7: Identify negotiation points and leverage."""
        points: list[str] = []

        if clause.clause_type == ClauseType.LIABILITY:
            points.append("Propose a liability cap (e.g., 12 months of fees)")
            points.append("Negotiate exclusion of indirect/consequential damages")
        if clause.clause_type == ClauseType.INDEMNIFICATION:
            points.append("Request mutual indemnification")
            points.append("Cap indemnification obligations")
        if clause.clause_type == ClauseType.TERMINATION:
            points.append("Negotiate longer notice period")
            points.append("Request cure period before termination")
        if clause.clause_type == ClauseType.NON_COMPETE:
            points.append("Narrow scope and duration")
            points.append("Add geographic limitations")
        if clause.clause_type == ClauseType.DATA_PROTECTION:
            points.append("Require data breach notification timeline")
            points.append("Specify data return/destruction obligations")

        if not points:
            points.append("Review clause for alignment with standard market terms")

        return StepResult(
            step_number=7,
            step_name="Negotiation Leverage",
            finding=f"Identified {len(points)} negotiation points: " + "; ".join(points),
            risk_contribution=0.0,
            confidence=0.70,
            details={"negotiation_points": points},
        )

    async def _step_regulatory_crossref(self, clause: Clause) -> StepResult:
        """Step 8: Cross-reference with applicable regulations."""
        regulations = self.kb.get_applicable_regulations(clause.clause_type.value)
        issues: list[str] = []

        if "data_protection" in clause.clause_type.value:
            if "consent" not in clause.text.lower():
                issues.append("May need explicit consent language (GDPR Art. 6)")
            if "retention" not in clause.text.lower() and "retain" not in clause.text.lower():
                issues.append("Consider adding data retention period (GDPR Art. 5(1)(e))")

        return StepResult(
            step_number=8,
            step_name="Regulatory Cross-Reference",
            finding=f"Applicable regulations: {', '.join(regulations) if regulations else 'general'}. "
                    + (f"Issues: {'; '.join(issues)}" if issues else "No regulatory issues found."),
            risk_contribution=len(issues) * 0.1,
            confidence=0.65,
            details={"regulations": regulations, "issues": issues},
        )

    async def _step_financial_exposure(self, clause: Clause) -> StepResult:
        """Step 9: Estimate financial exposure from the clause."""
        amounts = clause.financial_amounts
        has_liability = clause.clause_type in (ClauseType.LIABILITY, ClauseType.INDEMNIFICATION, ClauseType.LIMITATION)
        has_penalty = "penalty" in clause.text.lower() or "liquidated damages" in clause.text.lower()

        risk_contribution = 0.0
        exposure_notes: list[str] = []

        if amounts:
            exposure_notes.append(f"Financial amounts identified: {', '.join(amounts)}")
            risk_contribution += 0.2

        if has_liability:
            exposure_notes.append("Unlimited liability exposure risk")
            if not any(a.lower().startswith("$") for a in amounts):
                risk_contribution += 0.3
                exposure_notes.append("No liability cap found — potential unlimited exposure")

        if has_penalty:
            exposure_notes.append("Penalty/liquidated damages present")
            risk_contribution += 0.2

        return StepResult(
            step_number=9,
            step_name="Financial Exposure",
            finding="; ".join(exposure_notes) if exposure_notes else "No significant financial exposure identified.",
            risk_contribution=min(risk_contribution, 1.0),
            confidence=0.60,
            details={"amounts": amounts, "has_liability_clause": has_liability},
        )

    async def _step_remediation(self, clause: Clause, steps: list[StepResult]) -> StepResult:
        """Step 10: Suggest protective modifications."""
        suggestions: list[str] = []

        risk_step = steps[2]  # Risk assessment
        ambiguity_step = steps[4]  # Ambiguity detection

        if risk_step.risk_contribution > 0.5:
            suggestions.append("Consider adding protective language to limit exposure")
            suggestions.append("Add explicit definitions for key terms")

        if ambiguity_step.risk_contribution > 0.3:
            suggestions.append("Replace ambiguous terms with specific criteria")
            suggestions.append("Add measurable benchmarks where qualitative terms are used")

        if clause.clause_type == ClauseType.LIABILITY:
            suggestions.append("Add aggregate liability cap")
            suggestions.append("Exclude consequential, incidental, and punitive damages")
            suggestions.append("Carve out liabilities for gross negligence and willful misconduct")

        if clause.clause_type == ClauseType.TERMINATION:
            suggestions.append("Add cure period (e.g., 30 days written notice)")
            suggestions.append("Ensure survival clauses for critical provisions")
            suggestions.append("Add transition/termination assistance obligations")

        if clause.clause_type == ClauseType.DATA_PROTECTION:
            suggestions.append("Add data breach notification requirement (72 hours per GDPR)")
            suggestions.append("Specify data return/destruction obligations on termination")
            suggestions.append("Include audit rights for data processing")

        if not suggestions:
            suggestions.append("Clause appears reasonable — standard market terms recommended")

        return StepResult(
            step_number=10,
            step_name="Remediation",
            finding=f"Recommended modifications ({len(suggestions)}): " + "; ".join(suggestions),
            risk_contribution=0.0,
            confidence=0.70,
            details={"suggestions": suggestions},
        )

    def _step_confidence_scoring(self, steps: list[StepResult]) -> StepResult:
        """Step 11: Calculate overall confidence in the analysis."""
        confidences = [s.confidence for s in steps if s.confidence > 0]
        avg_confidence = sum(confidences) / len(confidences) if confidences else 0.5

        # Penalize if high-risk steps had low confidence
        risk_steps_low_conf = sum(
            1 for s in steps
            if s.risk_contribution > 0.5 and s.confidence < 0.6
        )
        penalty = risk_steps_low_conf * 0.1
        final_confidence = max(avg_confidence - penalty, 0.1)

        return StepResult(
            step_number=11,
            step_name="Confidence Scoring",
            finding=f"Overall analysis confidence: {final_confidence:.0%}. "
                    f"{'High-confidence analysis.' if final_confidence > 0.7 else 'Moderate confidence — manual review recommended.'}",
            risk_contribution=0.0,
            confidence=final_confidence,
            details={"avg_confidence": avg_confidence, "penalty": penalty},
        )

    async def _step_executive_summary(self, clause: Clause, steps: list[StepResult]) -> StepResult:
        """Step 12: Generate a plain-language executive summary."""
        risk_score = self._calculate_risk_score(steps)
        risk_level = self._score_to_risk_level(risk_score)
        risk_desc = {
            RiskLevel.CRITICAL: "🔴 CRITICAL RISK",
            RiskLevel.HIGH: "🟠 HIGH RISK",
            RiskLevel.MEDIUM: "🟡 MEDIUM RISK",
            RiskLevel.LOW: "🟢 LOW RISK",
            RiskLevel.NEGLIGIBLE: "⚪ NEGLIGIBLE RISK",
        }

        summary_parts = [
            f"{risk_desc[risk_level]}: This {clause.clause_type.value} clause",
        ]

        if clause.risk_indicators:
            summary_parts.append(
                f"contains {len(clause.risk_indicators)} risk indicator(s): "
                f"{', '.join(clause.risk_indicators[:5])}"
            )

        key_findings = []
        for step in steps:
            if step.risk_contribution > 0.3:
                key_findings.append(step.step_name)
        if key_findings:
            summary_parts.append(f"Key concerns: {', '.join(key_findings)}")

        return StepResult(
            step_number=12,
            step_name="Executive Summary",
            finding=". ".join(summary_parts) + ".",
            risk_contribution=0.0,
            confidence=steps[10].confidence,  # Use confidence score from step 11
        )

    def _calculate_risk_score(self, steps: list[StepResult]) -> float:
        """Calculate aggregate risk score from all steps (0-100)."""
        weights = {
            3: 0.25,   # Risk Assessment
            4: 0.15,   # Jurisdiction Comparison
            5: 0.15,   # Ambiguity Detection
            6: 0.10,   # Enforcement Likelihood
            8: 0.15,   # Regulatory Cross-Reference
            9: 0.20,   # Financial Exposure
        }
        weighted_score = 0.0
        for step in steps:
            weight = weights.get(step.step_number, 0.0)
            weighted_score += step.risk_contribution * weight

        return min(weighted_score * 100, 100)

    def _score_to_risk_level(self, score: float) -> RiskLevel:
        """Convert a 0-100 risk score to a RiskLevel enum."""
        if score >= 80:
            return RiskLevel.CRITICAL
        elif score >= 60:
            return RiskLevel.HIGH
        elif score >= 40:
            return RiskLevel.MEDIUM
        elif score >= 20:
            return RiskLevel.LOW
        return RiskLevel.NEGLIGIBLE

    def _derive_enforcement(self, step6: StepResult) -> EnforcementLikelihood:
        """Derive enforcement likelihood from step 6 results."""
        score = step6.details.get("score", 0.5)
        if score >= 0.8:
            return EnforcementLikelihood.VERY_LIKELY
        elif score >= 0.6:
            return EnforcementLikelihood.LIKELY
        elif score >= 0.4:
            return EnforcementLikelihood.UNCERTAIN
        elif score >= 0.2:
            return EnforcementLikelihood.UNLIKELY
        return EnforcementLikelihood.VERY_UNLIKELY

    def _extract_negotiation_points(self, step7: StepResult) -> list[str]:
        """Extract negotiation points from step 7."""
        return step7.details.get("negotiation_points", [])

    def _extract_remediation(self, step10: StepResult) -> list[str]:
        """Extract remediation suggestions from step 10."""
        return step10.details.get("suggestions", [])
