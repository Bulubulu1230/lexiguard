"""Summary Generator — Plain-language summaries, dashboards, and comparison reports.

Transforms technical analysis results into clear, actionable summaries
that non-legal professionals can understand and act upon.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..parsers.contract_parser import ParsedContract
    from ..parsers.policy_parser import ParsedPolicy
    from ..analyzers.clause_analyzer import ClauseAnalysis
    from ..analyzers.compliance_checker import ComplianceReport
    from ..analyzers.risk_scorer import RiskReport, RiskCategory, OverallRiskLevel


class SummaryGenerator:
    """Generate human-readable summaries from analysis results.

    Produces three types of output:
    - Plain-language summaries for non-legal audiences
    - Risk dashboards with visual scoring
    - Comparison reports across multiple documents
    """

    # ─── Contract Summary ─────────────────────────────────────────────────

    def generate_contract_summary(
        self,
        parsed: "ParsedContract",
        analyses: list["ClauseAnalysis"],
        compliance: "ComplianceReport",
        risk: "RiskReport",
    ) -> str:
        """Generate a plain-language summary of a contract analysis."""
        sections: list[str] = []

        # Header
        meta = parsed.metadata
        sections.append(self._header("📄 CONTRACT ANALYSIS SUMMARY"))
        if meta.contract_type:
            sections.append(f"Contract Type: {meta.contract_type}")
        if meta.parties:
            sections.append(f"Parties: {', '.join(meta.parties)}")
        if meta.effective_date:
            sections.append(f"Effective Date: {meta.effective_date}")
        if meta.governing_law:
            sections.append(f"Governing Law: {meta.governing_law}")
        sections.append("")

        # Risk Overview
        sections.append(self._header("⚠️ RISK OVERVIEW"))
        sections.append(risk.executive_summary)
        sections.append("")

        # Key Findings
        sections.append(self._header("🔍 KEY FINDINGS"))
        high_risk_clauses = [a for a in analyses if a.overall_risk.value in ("critical", "high")]
        if high_risk_clauses:
            for analysis in high_risk_clauses[:5]:
                sections.append(f"• [{analysis.overall_risk.value.upper()}] "
                              f"{analysis.clause.clause_type.value}: {analysis.plain_language_summary}")
        else:
            sections.append("No critical or high-risk clauses identified.")
        sections.append("")

        # Compliance
        sections.append(self._header("📋 COMPLIANCE STATUS"))
        sections.append(compliance.summary)
        sections.append("")

        # Negotiation Points
        all_negotiation: list[str] = []
        for a in analyses:
            all_negotiation.extend(a.negotiation_points)
        unique_negotiation = list(dict.fromkeys(all_negotiation))  # Deduplicate preserving order
        if unique_negotiation:
            sections.append(self._header("🤝 NEGOTIATION POINTS"))
            for i, point in enumerate(unique_negotiation[:10], 1):
                sections.append(f"{i}. {point}")
            sections.append("")

        # Recommendations
        if risk.recommendations:
            sections.append(self._header("💡 RECOMMENDATIONS"))
            for rec in risk.recommendations:
                sections.append(f"• {rec}")
            sections.append("")

        # Stats
        sections.append(self._header("📊 STATISTICS"))
        sections.append(f"Clauses Analyzed: {len(analyses)}")
        sections.append(f"Total Clauses: {parsed.section_count}")
        sections.append(f"Risk Score: {risk.overall_score:.1f}/100")
        sections.append(f"Compliance Score: {compliance.compliance_score:.1f}/100")

        return "\n".join(sections)

    # ─── Policy Summary ───────────────────────────────────────────────────

    def generate_policy_summary(
        self,
        parsed: "ParsedPolicy",
        analyses: list["ClauseAnalysis"],
        compliance: "ComplianceReport",
        risk: "RiskReport",
    ) -> str:
        """Generate a plain-language summary of a privacy policy/ToS analysis."""
        sections: list[str] = []

        # Header
        sections.append(self._header("🔒 PRIVACY POLICY / TOS ANALYSIS"))
        sections.append(f"Document Type: {parsed.policy_type.value.replace('_', ' ').title()}")
        if parsed.last_updated:
            sections.append(f"Last Updated: {parsed.last_updated}")
        if parsed.contact_info:
            sections.append(f"Contact: {parsed.contact_info}")
        sections.append("")

        # Risk Overview
        sections.append(self._header("⚠️ RISK OVERVIEW"))
        sections.append(risk.executive_summary)
        sections.append("")

        # Data Collection Practices
        if parsed.data_practices:
            sections.append(self._header("📊 DATA COLLECTION"))
            for practice in parsed.data_practices:
                sharing = "shared with third parties" if practice.shared_with_third_parties else "not shared"
                opt_out = "opt-out available" if practice.user_can_opt_out else "no opt-out"
                sections.append(f"• {practice.category.value}: {practice.description} "
                              f"({sharing}, {opt_out})")
            sections.append("")

        # User Rights
        if parsed.user_rights:
            sections.append(self._header("👤 YOUR RIGHTS"))
            for right in parsed.user_rights:
                sections.append(f"• {right.right_name}: {right.description[:150]}")
            sections.append("")

        # Liability Warnings
        if parsed.liability_clauses:
            sections.append(self._header("🚨 LIABILITY & LIMITATIONS"))
            for liability in parsed.liability_clauses:
                sections.append(f"• [{liability.severity.upper()}] {liability.clause_type}: "
                              f"{liability.text[:200]}")
            sections.append("")

        # Compliance
        sections.append(self._header("📋 COMPLIANCE"))
        sections.append(compliance.summary)
        sections.append("")

        # Recommendations
        if risk.recommendations:
            sections.append(self._header("💡 RECOMMENDATIONS"))
            for rec in risk.recommendations:
                sections.append(f"• {rec}")

        return "\n".join(sections)

    # ─── Risk Dashboard ───────────────────────────────────────────────────

    def generate_risk_dashboard(self, risk: "RiskReport") -> str:
        """Generate a visual risk dashboard using ASCII art."""
        lines: list[str] = []

        lines.append(self._header("📊 RISK DASHBOARD"))
        lines.append("")

        # Overall score bar
        bar = self._score_bar(risk.overall_score)
        lines.append(f"Overall Risk: {bar} {risk.overall_score:.1f}/100 ({risk.overall_level.value})")
        lines.append("")

        # Category breakdown
        lines.append("Category Breakdown:")
        lines.append("")
        for cat in risk.breakdown.categories:
            emoji = self._risk_emoji(cat.level)
            bar = self._score_bar(cat.score)
            lines.append(f"  {emoji} {cat.category.value.replace('_', ' ').title():.<25s} {bar} {cat.score:.1f}")
            if cat.factors:
                for factor in cat.factors[:2]:
                    lines.append(f"      └─ {factor}")
        lines.append("")

        # Critical findings
        if risk.critical_findings:
            lines.append(self._header("🔴 CRITICAL FINDINGS"))
            for finding in risk.critical_findings:
                lines.append(f"  {finding}")
            lines.append("")

        # Recommendations
        if risk.recommendations:
            lines.append(self._header("💡 TOP RECOMMENDATIONS"))
            for rec in risk.recommendations[:5]:
                lines.append(f"  {rec}")

        return "\n".join(lines)

    # ─── Comparison Report ────────────────────────────────────────────────

    def generate_comparison_report(
        self,
        results: list,  # list[AnalysisResult]
        document_names: list[str],
    ) -> str:
        """Generate a side-by-side comparison of multiple documents."""
        lines: list[str] = []

        lines.append(self._header("📊 DOCUMENT COMPARISON REPORT"))
        lines.append(f"Documents Compared: {len(results)}")
        lines.append("")

        # Summary table
        lines.append("Summary Comparison:")
        lines.append("")
        lines.append(f"  {'Document':<30s} {'Risk Score':>10s} {'Compliance':>12s} {'Clauses':>8s}")
        lines.append(f"  {'─' * 30} {'─' * 10} {'─' * 12} {'─' * 8}")

        for name, result in zip(document_names, results):
            lines.append(
                f"  {name:<30s} {result.risk_report.overall_score:>10.1f} "
                f"{result.compliance_report.compliance_score:>12.1f} "
                f"{result.clauses_analyzed:>8d}"
            )
        lines.append("")

        # Best/worst
        if len(results) >= 2:
            best_idx = min(range(len(results)), key=lambda i: results[i].risk_report.overall_score)
            worst_idx = max(range(len(results)), key=lambda i: results[i].risk_report.overall_score)

            lines.append(f"✅ Lowest Risk: {document_names[best_idx]} ({results[best_idx].risk_report.overall_score:.1f}/100)")
            lines.append(f"⚠️ Highest Risk: {document_names[worst_idx]} ({results[worst_idx].risk_report.overall_score:.1f}/100)")

        return "\n".join(lines)

    # ─── Helpers ──────────────────────────────────────────────────────────

    def _header(self, title: str) -> str:
        """Create a section header."""
        return f"\n{'═' * 60}\n  {title}\n{'═' * 60}"

    def _score_bar(self, score: float, width: int = 20) -> str:
        """Create an ASCII progress bar for a score."""
        filled = int(score / 100 * width)
        empty = width - filled
        return f"[{'█' * filled}{'░' * empty}]"

    def _risk_emoji(self, level: "OverallRiskLevel") -> str:
        """Get emoji for a risk level."""
        from ..analyzers.risk_scorer import OverallRiskLevel
        emojis = {
            OverallRiskLevel.CRITICAL: "🔴",
            OverallRiskLevel.HIGH: "🟠",
            OverallRiskLevel.MEDIUM: "🟡",
            OverallRiskLevel.LOW: "🟢",
            OverallRiskLevel.NEGLIGIBLE: "⚪",
        }
        return emojis.get(level, "❓")
