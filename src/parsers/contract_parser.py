"""Contract Parser — Decompose legal contracts into structured clauses.

Identifies parties, obligations, rights, terms, termination conditions,
payment schedules, liability limits, intellectual property assignments,
and dispute resolution mechanisms from raw contract text.
"""

import re
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class ClauseType(str, Enum):
    """Types of contract clauses recognized by LexiGuard."""
    PARTIES = "parties"
    DEFINITIONS = "definitions"
    OBLIGATIONS = "obligations"
    RIGHTS = "rights"
    PAYMENT = "payment"
    TERM = "term"
    TERMINATION = "termination"
    LIABILITY = "liability"
    INDEMNIFICATION = "indemnification"
    INTELLECTUAL_PROPERTY = "intellectual_property"
    CONFIDENTIALITY = "confidentiality"
    DATA_PROTECTION = "data_protection"
    DISPUTE_RESOLUTION = "dispute_resolution"
    GOVERNING_LAW = "governing_law"
    FORCE_MAJEURE = "force_majeure"
    ASSIGNMENT = "assignment"
    WARRANTY = "warranty"
    LIMITATION = "limitation"
    ENTIRE_AGREEMENT = "entire_agreement"
    AMENDMENT = "amendment"
    SEVERABILITY = "severability"
    NON_COMPETE = "non_compete"
    NON_SOLICITATION = "non_solicitation"
    INSURANCE = "insurance"
    AUDIT = "audit"
    COMPLIANCE = "compliance"
    GENERAL = "general"


# Clause classification patterns: (regex_pattern, ClauseType)
CLAUSE_PATTERNS: list[tuple[str, ClauseType]] = [
    (r"(?i)\b(party|parties|between|hereinafter)\b", ClauseType.PARTIES),
    (r"(?i)\b(definition|defined|means|shall mean)\b", ClauseType.DEFINITIONS),
    (r"(?i)\b(obligation|shall|must|agrees to|required to|undertakes)\b", ClauseType.OBLIGATIONS),
    (r"(?i)\b(right to|entitled|may at its sole)\b", ClauseType.RIGHTS),
    (r"(?i)\b(payment|fee|price|invoice|compensation|consideration)\b", ClauseType.PAYMENT),
    (r"(?i)\b(term of this|duration|effective date|period of)\b", ClauseType.TERM),
    (r"(?i)\b(terminat|cancel|expire|breach.*contract)\b", ClauseType.TERMINATION),
    (r"(?i)\b(liability|liable|damages|loss|limitation of)\b", ClauseType.LIABILITY),
    (r"(?i)\b(indemnif|hold harmless|defend)\b", ClauseType.INDEMNIFICATION),
    (r"(?i)\b(intellectual property|copyright|patent|trademark|trade secret)\b", ClauseType.INTELLECTUAL_PROPERTY),
    (r"(?i)\b(confidential|proprietary|non-disclosure|nda)\b", ClauseType.CONFIDENTIALITY),
    (r"(?i)\b(data protection|personal data|gdpr|ccpa|privacy|data processing)\b", ClauseType.DATA_PROTECTION),
    (r"(?i)\b(dispute|arbitration|mediation|jurisdiction|court)\b", ClauseType.DISPUTE_RESOLUTION),
    (r"(?i)\b(governing law|governed by|applicable law)\b", ClauseType.GOVERNING_LAW),
    (r"(?i)\b(force majeure|act of god|unforeseeable|pandemic)\b", ClauseType.FORCE_MAJEURE),
    (r"(?i)\b(assign|transfer|delegate)\b", ClauseType.ASSIGNMENT),
    (r"(?i)\b(warranty|warrant|represent|guarantee)\b", ClauseType.WARRANTY),
    (r"(?i)\b(limitation|cap|aggregate liability|total liability)\b", ClauseType.LIMITATION),
    (r"(?i)\b(entire agreement|entire understanding|supersedes)\b", ClauseType.ENTIRE_AGREEMENT),
    (r"(?i)\b(amend|modify|change.*written)\b", ClauseType.AMENDMENT),
    (r"(?i)\b(severab|invalid.*provision|enforceability)\b", ClauseType.SEVERABILITY),
    (r"(?i)\b(non-compete|noncompete|competition)\b", ClauseType.NON_COMPETE),
    (r"(?i)\b(non-solicit|solicitation|hire.*employees)\b", ClauseType.NON_SOLICITATION),
    (r"(?i)\b(insurance|coverage|policy.*insur)\b", ClauseType.INSURANCE),
    (r"(?i)\b(audit|inspect|review.*records)\b", ClauseType.AUDIT),
    (r"(?i)\b(comply|compliance|regulation|law|statute)\b", ClauseType.COMPLIANCE),
]


@dataclass
class Clause:
    """A single parsed clause from a contract."""
    clause_id: str
    clause_type: ClauseType
    text: str
    section_number: Optional[str] = None
    title: Optional[str] = None
    parties_involved: list[str] = field(default_factory=list)
    is_obligation: bool = False
    is_right: bool = False
    risk_indicators: list[str] = field(default_factory=list)
    key_terms: list[str] = field(default_factory=list)
    financial_amounts: list[str] = field(default_factory=list)
    dates: list[str] = field(default_factory=list)


@dataclass
class ContractMetadata:
    """High-level metadata extracted from a contract."""
    title: Optional[str] = None
    parties: list[str] = field(default_factory=list)
    effective_date: Optional[str] = None
    expiration_date: Optional[str] = None
    governing_law: Optional[str] = None
    total_value: Optional[str] = None
    contract_type: Optional[str] = None


@dataclass
class ParsedContract:
    """Complete parsed representation of a contract."""
    metadata: ContractMetadata
    clauses: list[Clause]
    raw_text: str
    section_count: int = 0
    risk_clause_count: int = 0


class ContractParser:
    """Parse legal contracts into structured, analyzable components.

    Uses pattern matching and heuristic NLP to segment contract text
    into individual clauses, classify each by type, and extract
    metadata such as parties, dates, and governing law.
    """

    # Common section heading patterns
    SECTION_PATTERN = re.compile(
        r"^(?:Section\s+)?(\d+(?:\.\d+)*)\s*[.)\-:\s]+\s*(.+?)$",
        re.MULTILINE,
    )
    ALL_CAPS_HEADING = re.compile(r"^([A-Z][A-Z\s]{5,})$", re.MULTILINE)

    PARTY_PATTERN = re.compile(
        r'(?:"([^"]+)"|([A-Z][A-Za-z\s,]+(?:Inc|LLC|Ltd|Corp|Corporation|Company|GmbH|AG|SA|BV)\.?))',
        re.MULTILINE,
    )
    DATE_PATTERN = re.compile(
        r"(?:dated?\s+|effective\s+(?:as\s+of\s+)?|commencing\s+)"
        r"((?:January|February|March|April|May|June|July|August|September|"
        r"October|November|December)\s+\d{1,2},?\s+\d{4}|\d{1,2}/\d{1,2}/\d{2,4})",
        re.IGNORECASE,
    )
    MONEY_PATTERN = re.compile(r"\$[\d,]+(?:\.\d{2})?(?:\s*(?:USD|EUR|GBP))?")

    def parse(self, text: str) -> ParsedContract:
        """Parse contract text into a structured ParsedContract object.

        Args:
            text: Raw contract text.

        Returns:
            ParsedContract with metadata, clauses, and classification.
        """
        sections = self._segment_sections(text)
        clauses: list[Clause] = []
        clause_idx = 0

        for section in sections:
            clause_type = self._classify_clause(section["text"])
            clause_id = f"C-{clause_idx:04d}"
            parties = self._extract_parties(section["text"])
            financials = self._extract_financials(section["text"])
            dates = self._extract_dates(section["text"])

            clause = Clause(
                clause_id=clause_id,
                clause_type=clause_type,
                text=section["text"],
                section_number=section.get("number"),
                title=section.get("title"),
                parties_involved=parties,
                is_obligation=clause_type == ClauseType.OBLIGATIONS,
                is_right=clause_type == ClauseType.RIGHTS,
                risk_indicators=self._detect_risk_indicators(section["text"]),
                key_terms=self._extract_key_terms(section["text"]),
                financial_amounts=financials,
                dates=dates,
            )
            clauses.append(clause)
            clause_idx += 1

        metadata = self._extract_metadata(text, clauses)
        risk_count = sum(1 for c in clauses if c.risk_indicators)

        return ParsedContract(
            metadata=metadata,
            clauses=clauses,
            raw_text=text,
            section_count=len(sections),
            risk_clause_count=risk_count,
        )

    def _segment_sections(self, text: str) -> list[dict]:
        """Split contract text into individual sections."""
        sections: list[dict] = []
        current_text: list[str] = []
        current_number: Optional[str] = None
        current_title: Optional[str] = None

        lines = text.split("\n")
        for line in lines:
            numbered_match = self.SECTION_PATTERN.match(line.strip())
            caps_match = self.ALL_CAPS_HEADING.match(line.strip())

            if numbered_match or caps_match:
                # Save previous section
                if current_text:
                    sections.append({
                        "number": current_number,
                        "title": current_title,
                        "text": "\n".join(current_text).strip(),
                    })

                if numbered_match:
                    current_number = numbered_match.group(1)
                    current_title = numbered_match.group(2).strip()
                else:
                    current_number = None
                    current_title = caps_match.group(1).strip() if caps_match else None
                current_text = [line]
            else:
                current_text.append(line)

        # Don't forget last section
        if current_text:
            sections.append({
                "number": current_number,
                "title": current_title,
                "text": "\n".join(current_text).strip(),
            })

        # If no sections found, treat entire text as one section
        if not sections and text.strip():
            sections.append({
                "number": None,
                "title": None,
                "text": text.strip(),
            })

        return sections

    def _classify_clause(self, text: str) -> ClauseType:
        """Classify a clause by its primary type using pattern matching."""
        scores: dict[ClauseType, int] = {}
        for pattern, clause_type in CLAUSE_PATTERNS:
            matches = len(re.findall(pattern, text))
            if matches:
                scores[clause_type] = scores.get(clause_type, 0) + matches

        if not scores:
            return ClauseType.GENERAL

        return max(scores, key=scores.get)  # type: ignore[arg-type]

    def _extract_parties(self, text: str) -> list[str]:
        """Extract named parties from clause text."""
        parties: list[str] = []
        for match in self.PARTY_PATTERN.finditer(text):
            party = match.group(1) or match.group(2)
            if party and party.strip() not in parties:
                parties.append(party.strip())
        return parties

    def _extract_financials(self, text: str) -> list[str]:
        """Extract monetary amounts from clause text."""
        return self.MONEY_PATTERN.findall(text)

    def _extract_dates(self, text: str) -> list[str]:
        """Extract dates from clause text."""
        return self.DATE_PATTERN.findall(text)

    def _detect_risk_indicators(self, text: str) -> list[str]:
        """Detect phrases that indicate potential legal risk."""
        risk_phrases = [
            "unlimited liability", "sole discretion", "without notice",
            "perpetual", "irrevocable", "waive", "hold harmless",
            "indemnify", "liquidated damages", "penalty",
            "non-compete", "exclusivity", "auto-renew",
            "notwithstanding", "in its entirety", "no refund",
            "assign all rights", "broad license", "no limitation",
            "unilateral", "at will", "forfeiture",
        ]
        found: list[str] = []
        text_lower = text.lower()
        for phrase in risk_phrases:
            if phrase in text_lower:
                found.append(phrase)
        return found

    def _extract_key_terms(self, text: str) -> list[str]:
        """Extract legally significant terms from clause text."""
        term_patterns = [
            r"(?i)\b(?:shall|must|may not|shall not|is required to)\b.*?[.;]",
            r"(?i)\b(?:within\s+\d+\s+(?:days|months|years))\b",
            r"(?i)\b(?:not\s+to\s+exceed|up\s+to|at\s+least|no\s+(?:more|less)\s+than)\b.*?\d+",
        ]
        terms: list[str] = []
        for pattern in term_patterns:
            for match in re.finditer(pattern, text):
                terms.append(match.group(0).strip()[:200])
        return terms

    def _extract_metadata(self, text: str, clauses: list[Clause]) -> ContractMetadata:
        """Extract high-level contract metadata."""
        parties = self._extract_parties(text)
        dates = self._extract_dates(text)

        # Determine contract type
        contract_type = "general"
        text_lower = text.lower()
        type_keywords = {
            "saas": "SaaS Agreement",
            "software as a service": "SaaS Agreement",
            "employment": "Employment Agreement",
            "non-disclosure": "Non-Disclosure Agreement",
            "nda": "Non-Disclosure Agreement",
            "service agreement": "Service Agreement",
            "licensing": "License Agreement",
            "lease": "Lease Agreement",
            "consulting": "Consulting Agreement",
            "purchase": "Purchase Agreement",
            "partnership": "Partnership Agreement",
        }
        for keyword, c_type in type_keywords.items():
            if keyword in text_lower:
                contract_type = c_type
                break

        # Extract governing law
        governing_law: Optional[str] = None
        for clause in clauses:
            if clause.clause_type == ClauseType.GOVERNING_LAW:
                match = re.search(
                    r"(?i)laws?\s+of\s+(?:the\s+)?([A-Za-z\s]+)",
                    clause.text,
                )
                if match:
                    governing_law = match.group(1).strip()
                break

        return ContractMetadata(
            parties=parties,
            effective_date=dates[0] if dates else None,
            governing_law=governing_law,
            contract_type=contract_type,
        )
