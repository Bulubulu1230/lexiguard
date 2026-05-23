"""Policy Parser — Parse privacy policies and Terms of Service.

Extracts data collection practices, user rights, liability clauses,
cookie usage, third-party sharing, data retention policies, and
compliance-relevant provisions from privacy policies and ToS documents.
"""

import re
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class PolicyType(str, Enum):
    PRIVACY_POLICY = "privacy_policy"
    TERMS_OF_SERVICE = "terms_of_service"
    COOKIE_POLICY = "cookie_policy"
    DATA_PROCESSING = "data_processing"
    ACCEPTABLE_USE = "acceptable_use"
    UNKNOWN = "unknown"


class DataCategory(str, Enum):
    """Categories of personal data that policies may reference."""
    CONTACT = "contact_info"         # name, email, phone, address
    FINANCIAL = "financial_info"     # payment, bank, credit card
    BEHAVIORAL = "behavioral_info"   # browsing, usage analytics
    DEVICE = "device_info"           # IP, cookies, device ID
    BIOMETRIC = "biometric_info"     # fingerprint, facial recognition
    HEALTH = "health_info"           # medical records, fitness data
    LOCATION = "location_info"       # GPS, geolocation
    SOCIAL = "social_info"           # social media profiles, contacts
    CHILDREN = "children_info"       # data from minors
    SENSITIVE = "sensitive_info"     # race, religion, political, sexual orientation
    EMPLOYMENT = "employment_info"   # work history, performance
    COMMUNICATION = "communication_info"  # emails, messages, call logs


@dataclass
class DataPractice:
    """A specific data collection or processing practice."""
    category: DataCategory
    description: str
    purpose: str = ""
    retention_period: Optional[str] = None
    shared_with_third_parties: bool = False
    third_party_names: list[str] = field(default_factory=list)
    user_can_opt_out: bool = False
    legal_basis: Optional[str] = None  # GDPR Article 6 basis


@dataclass
class UserRight:
    """A right granted to the user by the policy."""
    right_name: str
    description: str
    how_to_exercise: str = ""
    limitations: str = ""
    response_timeframe: Optional[str] = None


@dataclass
class LiabilityClause:
    """A liability-related provision in the policy."""
    clause_type: str  # "limitation", "disclaimer", "indemnification", "warranty_disclaimer"
    text: str
    severity: str = "medium"  # low, medium, high, critical
    affects_user_rights: bool = False


@dataclass
class ParsedPolicy:
    """Complete parsed representation of a privacy policy or ToS."""
    policy_type: PolicyType
    data_practices: list[DataPractice]
    user_rights: list[UserRight]
    liability_clauses: list[LiabilityClause]
    third_party_disclosures: list[str]
    cookie_usage: list[str]
    data_retention_clauses: list[str]
    arbitration_clauses: list[str]
    modification_clauses: list[str]
    contact_info: Optional[str] = None
    last_updated: Optional[str] = None
    raw_text: str = ""
    compliance_gaps: list[str] = field(default_factory=list)


class PolicyParser:
    """Parse privacy policies and Terms of Service into structured data.

    Identifies data collection practices, user rights, liability clauses,
    third-party sharing, cookie usage, and compliance-relevant provisions.
    """

    # Patterns for detecting policy type
    POLICY_TYPE_PATTERNS: list[tuple[str, PolicyType]] = [
        (r"(?i)privacy\s+policy", PolicyType.PRIVACY_POLICY),
        (r"(?i)terms\s+of\s+(?:service|use)", PolicyType.TERMS_OF_SERVICE),
        (r"(?i)cookie\s+(?:policy|notice)", PolicyType.COOKIE_POLICY),
        (r"(?i)data\s+processing\s+(?:agreement|addendum)", PolicyType.DATA_PROCESSING),
        (r"(?i)acceptable\s+use\s+policy", PolicyType.ACCEPTABLE_USE),
    ]

    # Data collection patterns mapped to categories
    DATA_COLLECTION_PATTERNS: list[tuple[str, DataCategory, str]] = [
        (r"(?i)(?:collect|gather|process)\s+(?:your\s+)?(?:name|email|phone|address|contact)", DataCategory.CONTACT, "contact information"),
        (r"(?i)(?:collect|gather|process)\s+(?:your\s+)?(?:payment|credit card|bank|financial)", DataCategory.FINANCIAL, "financial information"),
        (r"(?i)(?:collect|track|monitor)\s+(?:your\s+)?(?:browsing|usage|behavior|activity)", DataCategory.BEHAVIORAL, "behavioral information"),
        (r"(?i)(?:collect|receive)\s+(?:your\s+)?(?:IP address|device|cookie|browser)", DataCategory.DEVICE, "device information"),
        (r"(?i)(?:collect|process)\s+(?:your\s+)?(?:biometric|fingerprint|facial)", DataCategory.BIOMETRIC, "biometric information"),
        (r"(?i)(?:collect|process)\s+(?:your\s+)?(?:health|medical|fitness)", DataCategory.HEALTH, "health information"),
        (r"(?i)(?:collect|track)\s+(?:your\s+)?(?:location|GPS|geolocation)", DataCategory.LOCATION, "location information"),
        (r"(?i)(?:collect|access)\s+(?:your\s+)?(?:social media|contacts|friends)", DataCategory.SOCIAL, "social information"),
        (r"(?i)(?:collect|process)\s+(?:information\s+)?(?:from\s+)?(?:children|minors)", DataCategory.CHILDREN, "children's information"),
        (r"(?i)(?:collect|process)\s+(?:your\s+)?(?:race|religion|political|sexual orientation|sensitive)", DataCategory.SENSITIVE, "sensitive information"),
    ]

    # User rights patterns
    USER_RIGHTS_PATTERNS: list[tuple[str, str]] = [
        (r"(?i)(?:you\s+(?:have\s+)?(?:the\s+)?right\s+to|you\s+may)\s+(?:access|view|request\s+access)", "Right of Access"),
        (r"(?i)(?:you\s+(?:have\s+)?(?:the\s+)?right\s+to|you\s+may)\s+(?:correct|rectify|update)", "Right to Rectification"),
        (r"(?i)(?:you\s+(?:have\s+)?(?:the\s+)?right\s+to|you\s+may)\s+(?:delete|erase|request\s+deletion)", "Right to Erasure"),
        (r"(?i)(?:you\s+(?:have\s+)?(?:the\s+)?right\s+to|you\s+may)\s+(?:port|export|transfer|download)", "Right to Data Portability"),
        (r"(?i)(?:you\s+(?:have\s+)?(?:the\s+)?right\s+to|you\s+may)\s+(?:opt\s*out|withdraw|revoke|object)", "Right to Object / Opt-Out"),
        (r"(?i)(?:you\s+(?:have\s+)?(?:the\s+)?right\s+to|you\s+may)\s+(?:restrict|limit|block)", "Right to Restrict Processing"),
        (r"(?i)do\s+not\s+(?:sell|share)\s+(?:my\s+)?(?:personal\s+)?(?:information|data)", "Do Not Sell (CCPA)"),
        (r"(?i)right\s+not\s+to\s+be\s+subject\s+to\s+(?:automated|algorithmic)", "Right Against Automated Decision-Making"),
    ]

    # Liability patterns
    LIABILITY_PATTERNS: list[tuple[str, str, str]] = [
        (r"(?i)(?:not\s+)?(?:liable|responsible)\s+for\s+(?:any\s+)?(?:indirect|incidental|consequential|special|punitive)", "limitation", "high"),
        (r"(?i)(?:disclaim|no\s+warranty|as[\s-]is|without\s+(?:any\s+)?warranty|without\s+guarantee)", "warranty_disclaimer", "high"),
        (r"(?i)(?:total|aggregate|maximum)\s+(?:liability|damages)\s+(?:shall\s+)?(?:not\s+exceed|be\s+limited\s+to|be\s+capped\s+at)", "limitation", "critical"),
        (r"(?i)(?:you\s+)?(?:agree\s+to\s+)?(?:indemnify|hold\s+harmless|defend\s+and\s+indemnify)", "indemnification", "critical"),
        (r"(?i)(?:we\s+)?(?:may\s+)?(?:suspend|terminate|disable|revoke)\s+(?:your\s+)?(?:account|access|service)\s+(?:at\s+(?:any\s+time|our\s+(?:sole\s+)?discretion))", "termination_right", "high"),
        (r"(?i)(?:binding\s+)?arbitration|waive\s+(?:your\s+)?right\s+to\s+(?:a\s+)?(?:jury|class\s+action)", "arbitration", "critical"),
        (r"(?i)(?:we\s+)?(?:reserve\s+the\s+right|may)\s+(?:modify|change|update)\s+(?:these\s+)?(?:terms|policy)\s+(?:at\s+any\s+time|without\s+notice)", "modification_right", "high"),
    ]

    def parse(self, text: str) -> ParsedPolicy:
        """Parse a privacy policy or ToS document.

        Args:
            text: Raw policy text.

        Returns:
            ParsedPolicy with all extracted information.
        """
        policy_type = self._detect_policy_type(text)
        data_practices = self._extract_data_practices(text)
        user_rights = self._extract_user_rights(text)
        liability_clauses = self._extract_liability_clauses(text)
        third_party_disclosures = self._extract_third_party_disclosures(text)
        cookie_usage = self._extract_cookie_usage(text)
        data_retention = self._extract_retention_clauses(text)
        arbitration = self._extract_arbitration_clauses(text)
        modification = self._extract_modification_clauses(text)
        contact_info = self._extract_contact_info(text)
        last_updated = self._extract_last_updated(text)

        return ParsedPolicy(
            policy_type=policy_type,
            data_practices=data_practices,
            user_rights=user_rights,
            liability_clauses=liability_clauses,
            third_party_disclosures=third_party_disclosures,
            cookie_usage=cookie_usage,
            data_retention_clauses=data_retention,
            arbitration_clauses=arbitration,
            modification_clauses=modification,
            contact_info=contact_info,
            last_updated=last_updated,
            raw_text=text,
        )

    def _detect_policy_type(self, text: str) -> PolicyType:
        """Detect the type of policy document."""
        for pattern, ptype in self.POLICY_TYPE_PATTERNS:
            if re.search(pattern, text):
                return ptype
        return PolicyType.UNKNOWN

    def _extract_data_practices(self, text: str) -> list[DataPractice]:
        """Extract data collection and processing practices."""
        practices: list[DataPractice] = []
        text_lower = text.lower()

        # Split into paragraphs for context
        paragraphs = re.split(r"\n\s*\n", text)

        for pattern, category, description in self.DATA_COLLECTION_PATTERNS:
            if re.search(pattern, text):
                # Find context paragraph
                purpose = ""
                retention = None
                for para in paragraphs:
                    if re.search(pattern, para, re.IGNORECASE):
                        purpose = self._extract_purpose(para)
                        retention = self._extract_retention(para)
                        break

                practices.append(DataPractice(
                    category=category,
                    description=description,
                    purpose=purpose,
                    retention_period=retention,
                    shared_with_third_parties=self._check_third_party_sharing(text),
                    user_can_opt_out=self._check_opt_out(text, description),
                ))

        return practices

    def _extract_user_rights(self, text: str) -> list[UserRight]:
        """Extract user rights mentioned in the policy."""
        rights: list[UserRight] = []
        for pattern, right_name in self.USER_RIGHTS_PATTERNS:
            match = re.search(pattern, text)
            if match:
                # Get surrounding context
                start = max(0, match.start() - 50)
                end = min(len(text), match.end() + 300)
                context = text[start:end].strip()

                rights.append(UserRight(
                    right_name=right_name,
                    description=context,
                ))
        return rights

    def _extract_liability_clauses(self, text: str) -> list[LiabilityClause]:
        """Extract liability-related clauses."""
        clauses: list[LiabilityClause] = []
        for pattern, clause_type, severity in self.LIABILITY_PATTERNS:
            match = re.search(pattern, text)
            if match:
                start = max(0, match.start() - 20)
                end = min(len(text), match.end() + 300)
                clauses.append(LiabilityClause(
                    clause_type=clause_type,
                    text=text[start:end].strip(),
                    severity=severity,
                    affects_user_rights=clause_type in ("indemnification", "arbitration", "termination_right"),
                ))
        return clauses

    def _extract_third_party_disclosures(self, text: str) -> list[str]:
        """Extract third-party sharing and disclosure provisions."""
        disclosures: list[str] = []
        patterns = [
            r"(?i)(?:share|disclose|provide)\s+(?:your\s+)?(?:personal\s+)?(?:information|data)\s+(?:with|to)\s+(?:third[\s-]party|partner|vendor|affiliate|service\s+provider)",
            r"(?i)(?:third[\s-]party|partner|vendor|advertiser|analytics)\s+(?:may\s+)?(?:collect|receive|access|process)",
        ]
        for pattern in patterns:
            for match in re.finditer(pattern, text):
                start = max(0, match.start() - 20)
                end = min(len(text), match.end() + 300)
                disclosures.append(text[start:end].strip())
        return disclosures

    def _extract_cookie_usage(self, text: str) -> list[str]:
        """Extract cookie and tracking technology provisions."""
        cookies: list[str] = []
        pattern = r"(?i)(?:cookie|web\s+beacon|pixel|tracker|fingerprint)\b[^.]*\."
        for match in re.finditer(pattern, text):
            cookies.append(match.group(0).strip())
        return cookies[:20]  # Cap to prevent flooding

    def _extract_retention_clauses(self, text: str) -> list[str]:
        """Extract data retention provisions."""
        clauses: list[str] = []
        pattern = r"(?i)(?:retain|store|keep)\s+(?:your\s+)?(?:personal\s+)?(?:data|information)[^.]*\."
        for match in re.finditer(pattern, text):
            clauses.append(match.group(0).strip())
        return clauses

    def _extract_arbitration_clauses(self, text: str) -> list[str]:
        """Extract arbitration and dispute resolution clauses."""
        clauses: list[str] = []
        pattern = r"(?i)(?:arbitrat|mediat|dispute\s+resolut|class\s+action\s+waiver)[^.]*\."
        for match in re.finditer(pattern, text):
            clauses.append(match.group(0).strip())
        return clauses

    def _extract_modification_clauses(self, text: str) -> list[str]:
        """Extract clauses about policy modification."""
        clauses: list[str] = []
        pattern = r"(?i)(?:modif|chang|updat|revis)\s+(?:this|these)\s+(?:policy|terms|agreement)[^.]*\."
        for match in re.finditer(pattern, text):
            clauses.append(match.group(0).strip())
        return clauses

    def _extract_contact_info(self, text: str) -> Optional[str]:
        """Extract contact information from the policy."""
        email_match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
        return email_match.group(0) if email_match else None

    def _extract_last_updated(self, text: str) -> Optional[str]:
        """Extract last updated date."""
        match = re.search(
            r"(?i)(?:last\s+updated|effective\s+date|revised)\s*:?\s*"
            r"((?:January|February|March|April|May|June|July|August|September|"
            r"October|November|December)\s+\d{1,2},?\s+\d{4}|\d{1,2}/\d{1,2}/\d{2,4})",
            text,
        )
        return match.group(1) if match else None

    def _extract_purpose(self, paragraph: str) -> str:
        """Extract the stated purpose of data collection from a paragraph."""
        purpose_match = re.search(
            r"(?i)(?:for|in\s+order\s+to|to|purpose\s+(?:of|is))\s+([^.]+)",
            paragraph,
        )
        return purpose_match.group(1).strip() if purpose_match else "not specified"

    def _extract_retention(self, paragraph: str) -> Optional[str]:
        """Extract retention period from a paragraph."""
        match = re.search(
            r"(?i)(?:retain|keep|store)\s+.{0,50}(?:for|period\s+of)\s+(\d+\s+(?:days|months|years|hours))",
            paragraph,
        )
        if match:
            return match.group(1)
        match = re.search(r"(?i)(?:as\s+long\s+as\s+(?:necessary|needed|required))", paragraph)
        return match.group(0) if match else None

    def _check_third_party_sharing(self, text: str) -> bool:
        """Check if the policy mentions sharing data with third parties."""
        return bool(re.search(
            r"(?i)(?:share|disclose|provide)\s+.{0,30}(?:with|to)\s+.{0,30}(?:third[\s-]party|partner|vendor|affiliate)",
            text,
        ))

    def _check_opt_out(self, text: str, data_type: str) -> bool:
        """Check if users can opt out of a specific data collection."""
        opt_out_patterns = [
            r"(?i)opt[\s-]out",
            r"(?i)withdraw\s+(?:your\s+)?consent",
            r"(?i)right\s+to\s+(?:refuse|decline|reject)",
            r"(?i)disable|turn\s+off|unsubscribe",
        ]
        for pattern in opt_out_patterns:
            if re.search(pattern, text):
                return True
        return False
