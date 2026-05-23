"""LexiGuard Engine — Main orchestrator for legal document analysis.

Coordinates the full analysis pipeline:
  1. Parse document (contract or policy)
  2. Analyze each clause (12-step reasoning)
  3. Check regulatory compliance
  4. Calculate risk scores
  5. Generate plain-language summary
"""

import asyncio
import time
from dataclasses import dataclass, field
from typing import Optional

from ..parsers.contract_parser import ContractParser, ParsedContract, Clause
from ..parsers.policy_parser import PolicyParser, ParsedPolicy
from ..analyzers.clause_analyzer import ClauseAnalyzer, ClauseAnalysis
from ..analyzers.compliance_checker import ComplianceChecker, ComplianceReport
from ..analyzers.risk_scorer import RiskScorer, RiskReport
from ..engines.summary_generator import SummaryGenerator
from ..utils.ai_client import AIClient, TokenUsage


@dataclass
class AnalysisConfig:
    """Configuration for an analysis run."""
    jurisdictions: list[str] = field(default_factory=lambda: ["US", "EU"])
    regulations: list[str] = field(default_factory=lambda: ["GDPR", "CCPA"])
    max_clause_depth: int = 50  # Max clauses to analyze in detail
    include_plain_language: bool = True
    include_comparison: bool = False
    ai_model: Optional[str] = None
    parallel_analyses: int = 4


@dataclass
class AnalysisResult:
    """Complete result of a LexiGuard analysis run."""
    document_type: str
    parsed_contract: Optional[ParsedContract]
    parsed_policy: Optional[ParsedPolicy]
    clause_analyses: list[ClauseAnalysis]
    compliance_report: ComplianceReport
    risk_report: RiskReport
    plain_language_summary: str
    risk_dashboard: str
    total_token_usage: TokenUsage
    processing_time_seconds: float
    clauses_analyzed: int
    clauses_skipped: int


class LexiGuardEngine:
    """Main orchestrator for LexiGuard legal document analysis.

    Coordinates parsing, analysis, compliance checking, risk scoring,
    and summary generation into a unified pipeline.
    """

    def __init__(self, ai_client: Optional[AIClient] = None, config: Optional[AnalysisConfig] = None):
        self.config = config or AnalysisConfig()
        self.ai = ai_client or AIClient()
        self.contract_parser = ContractParser()
        self.policy_parser = PolicyParser()
        self.clause_analyzer = ClauseAnalyzer(ai_client=self.ai)
        self.compliance_checker = ComplianceChecker(regulations=self.config.regulations)
        self.risk_scorer = RiskScorer()
        self.summary_generator = SummaryGenerator()

    async def analyze_contract(
        self,
        text: str,
        title: Optional[str] = None,
        config: Optional[AnalysisConfig] = None,
    ) -> AnalysisResult:
        """Analyze a legal contract end-to-end.

        Args:
            text: Raw contract text.
            title: Optional contract title.
            config: Override default analysis configuration.

        Returns:
            AnalysisResult with full analysis output.
        """
        cfg = config or self.config
        start_time = time.time()

        # Step 1: Parse
        parsed = self.contract_parser.parse(text)

        # Step 2: Analyze clauses (with concurrency control)
        clause_analyses = await self._analyze_clauses(parsed.clauses, cfg)

        # Step 3: Compliance check
        compliance = self.compliance_checker.check(text, document_type="contract")

        # Step 4: Risk scoring
        risk = self.risk_scorer.score(
            clause_analyses=[
                {
                    "clause_id": ca.clause.clause_id,
                    "clause_type": ca.clause.clause_type.value,
                    "risk_score": ca.risk_score,
                    "risk_indicators": ca.clause.risk_indicators,
                    "risk_level": ca.overall_risk.value,
                }
                for ca in clause_analyses
            ],
            compliance_score=compliance.compliance_score,
            compliance_gaps=compliance.critical_gaps,
        )

        # Step 5: Generate summaries
        plain_summary = self.summary_generator.generate_contract_summary(
            parsed, clause_analyses, compliance, risk
        )
        dashboard = self.summary_generator.generate_risk_dashboard(risk)

        # Aggregate token usage
        total_usage = TokenUsage()
        for ca in clause_analyses:
            total_usage += ca.token_usage

        elapsed = time.time() - start_time
        analyzed = len(clause_analyses)
        skipped = max(0, len(parsed.clauses) - analyzed)

        return AnalysisResult(
            document_type="contract",
            parsed_contract=parsed,
            parsed_policy=None,
            clause_analyses=clause_analyses,
            compliance_report=compliance,
            risk_report=risk,
            plain_language_summary=plain_summary,
            risk_dashboard=dashboard,
            total_token_usage=total_usage,
            processing_time_seconds=elapsed,
            clauses_analyzed=analyzed,
            clauses_skipped=skipped,
        )

    async def analyze_policy(
        self,
        text: str,
        config: Optional[AnalysisConfig] = None,
    ) -> AnalysisResult:
        """Analyze a privacy policy or Terms of Service.

        Args:
            text: Raw policy text.
            config: Override default analysis configuration.

        Returns:
            AnalysisResult with full analysis output.
        """
        cfg = config or self.config
        start_time = time.time()

        # Step 1: Parse
        parsed = self.policy_parser.parse(text)

        # Step 2: Convert parsed practices into virtual clauses for analysis
        virtual_clauses = self._policy_to_clauses(parsed)

        # Step 3: Analyze virtual clauses
        clause_analyses = await self._analyze_clauses(virtual_clauses, cfg)

        # Step 4: Compliance check
        compliance = self.compliance_checker.check(text, document_type="policy")

        # Step 5: Risk scoring
        risk = self.risk_scorer.score(
            clause_analyses=[
                {
                    "clause_id": ca.clause.clause_id,
                    "clause_type": ca.clause.clause_type.value,
                    "risk_score": ca.risk_score,
                    "risk_indicators": ca.clause.risk_indicators,
                    "risk_level": ca.overall_risk.value,
                }
                for ca in clause_analyses
            ],
            compliance_score=compliance.compliance_score,
            compliance_gaps=compliance.critical_gaps,
        )

        # Step 6: Generate summaries
        plain_summary = self.summary_generator.generate_policy_summary(
            parsed, clause_analyses, compliance, risk
        )
        dashboard = self.summary_generator.generate_risk_dashboard(risk)

        total_usage = TokenUsage()
        for ca in clause_analyses:
            total_usage += ca.token_usage

        elapsed = time.time() - start_time

        return AnalysisResult(
            document_type="policy",
            parsed_contract=None,
            parsed_policy=parsed,
            clause_analyses=clause_analyses,
            compliance_report=compliance,
            risk_report=risk,
            plain_language_summary=plain_summary,
            risk_dashboard=dashboard,
            total_token_usage=total_usage,
            processing_time_seconds=elapsed,
            clauses_analyzed=len(clause_analyses),
            clauses_skipped=0,
        )

    async def _analyze_clauses(self, clauses: list[Clause], cfg: AnalysisConfig) -> list[ClauseAnalysis]:
        """Analyze clauses with concurrency control."""
        to_analyze = clauses[:cfg.max_clause_depth]
        semaphore = asyncio.Semaphore(cfg.parallel_analyses)

        async def _analyze_one(clause: Clause) -> ClauseAnalysis:
            async with semaphore:
                return await self.clause_analyzer.analyze(clause, jurisdictions=cfg.jurisdictions)

        tasks = [_analyze_one(c) for c in to_analyze]
        return await asyncio.gather(*tasks)

    def _policy_to_clauses(self, parsed: ParsedPolicy) -> list[Clause]:
        """Convert parsed policy elements into virtual Clause objects for analysis."""
        from ..parsers.contract_parser import ClauseType

        clauses: list[Clause] = []
        idx = 0

        for practice in parsed.data_practices:
            clauses.append(Clause(
                clause_id=f"P-{idx:04d}",
                clause_type=ClauseType.DATA_PROTECTION,
                text=f"Data collection: {practice.description}. Purpose: {practice.purpose}. "
                     f"Retention: {practice.retention_period or 'not specified'}. "
                     f"Third-party sharing: {'yes' if practice.shared_with_third_parties else 'no'}.",
                risk_indicators=["data_collection"] if practice.shared_with_third_parties else [],
            ))
            idx += 1

        for liability in parsed.liability_clauses:
            clauses.append(Clause(
                clause_id=f"P-{idx:04d}",
                clause_type=ClauseType.LIABILITY,
                text=liability.text,
                risk_indicators=[liability.clause_type, liability.severity],
            ))
            idx += 1

        for arbitration in parsed.arbitration_clauses:
            clauses.append(Clause(
                clause_id=f"P-{idx:04d}",
                clause_type=ClauseType.DISPUTE_RESOLUTION,
                text=arbitration,
                risk_indicators=["arbitration_clause", "waiver"],
            ))
            idx += 1

        for mod_clause in parsed.modification_clauses:
            clauses.append(Clause(
                clause_id=f"P-{idx:04d}",
                clause_type=ClauseType.AMENDMENT,
                text=mod_clause,
                risk_indicators=["unilateral_modification"],
            ))
            idx += 1

        return clauses

    def generate_comparison_report(
        self,
        results: list[AnalysisResult],
        document_names: list[str],
    ) -> str:
        """Generate a comparison report across multiple analyzed documents.

        Args:
            results: List of AnalysisResult objects.
            document_names: Names/labels for each document.

        Returns:
            Formatted comparison report string.
        """
        return self.summary_generator.generate_comparison_report(results, document_names)
