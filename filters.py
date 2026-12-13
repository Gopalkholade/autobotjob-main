import re

# Domain Allowlist: Data Analytics, Data Science, Data Engineering, and AI/ML Engineering
DATA_AI_KEYWORDS = [
    # Data Analytics & BI
    r"\bdata\s+analyst\b",
    r"\bdata\s+analytics\b",
    r"\banalytics\s+engineer\b",
    r"\bproduct\s+(?:data\s+)?analyst\b",
    r"\bbusiness\s+intelligence\b",
    r"\bbusiness\s+data\s+analyst\b",
    r"\bbi\s+(?:analyst|developer|engineer|specialist)\b",
    r"\b(?:power\s*bi|tableau|looker)\s+(?:analyst|developer|engineer|specialist)\b",
    r"\b(?:growth|marketing|operations|revenue|pricing|risk|fraud|supply\s+chain|healthcare|clinical|people|hr|financial)\s+data\s+analyst\b",
    r"\b(?:product|growth|marketing|operations|revenue|pricing|risk|fraud|people|customer|digital|web|supply\s+chain)\s+analytics\b",
    r"\bquantitative\s+analyst\b",
    r"\bquant\s+analyst\b",
    r"\binsights\s+analyst\b",
    r"\breporting\s+analyst\b",
    r"\bstatistical\s+analyst\b",
    r"\bdata\s+visualization\b",

    # Data Science & Research
    r"\bdata\s+scientist\b",
    r"\bdata\s+science\b",
    r"\bdecision\s+scientist\b",
    r"\bdecision\s+science\b",
    r"\bapplied\s+scientist\b",
    r"\bquantitative\s+(?:researcher|scientist)\b",
    r"\bstatistician\b",
    r"\bexperimentation\s+scientist\b",

    # Data Engineering (Analytics & ML Pipelines)
    r"\bdata\s+engineer\b",
    r"\bdata\s+platform\s+engineer\b",
    r"\bdata\s+pipeline\s+engineer\b",
    r"\betl\s+(?:engineer|developer)\b",

    # AI / ML Engineering
    r"\bmachine\s+learning\b",
    r"\bml\s+engineer\b",
    r"\bml\s+scientist\b",
    r"\bml\s+software\s+engineer\b",
    r"\bml\s+platform\b",
    r"\bmlops\b",
    r"\bml\s+ops\b",
    r"\bai\s*/\s*ml\b",
    r"\bml\s*/\s*ai\b",
    r"\bai\s*&\s*ml\b",
    r"\bml\s*&\s*ai\b",
    r"\bai\s+engineer\b",
    r"\bai\s+software\s+engineer\b",
    r"\bai\s+product\s+engineer\b",
    r"\bai\s+platform\s+engineer\b",
    r"\bai\s+systems\s+engineer\b",
    r"\bai\s+solutions\s+engineer\b",
    r"\bai\s+research\s+(?:engineer|scientist)\b",
    r"\bai\s+researcher\b",
    r"\bml\s+researcher\b",
    r"\bai\s+scientist\b",
    r"\bapplied\s+(?:ai|ml)\b",
    r"\bforward[- ]deployed\s+ai\b",
    r"\bdeep\s+learning\b",
    r"\bcomputer\s+vision\b",
    r"\bnlp\s+(?:engineer|scientist|researcher)\b",
    r"\bnatural\s+language\s+processing\b",
    r"\b(?:llm|genai|generative\s+ai|agentic\s+ai)\s+(?:engineer|scientist|developer|researcher|specialist)\b",
    r"\bgenerative\s+ai\b",
    r"\bgenai\b",
    r"\bartificial\s+intelligence\b",
    r"\bresearch\s+engineer\b",
    r"\bresearch\s+scientist\b",
    r"\bmodel\s+evaluation\b",
    r"\bprompt\s+engineer\b",
    r"\bsoftware\s+engineer\s*[-–,/|]\s*(?:ai|ml|data)\b",
]
DATA_AI_REGEX = re.compile("|".join(DATA_AI_KEYWORDS), re.IGNORECASE)

# Seniority Blocklist
SENIOR_KEYWORDS = [
    r"\bsenior\b",
    r"\bsr\.?\b",
    r"\blead\b",
    r"\bstaff\b",
    r"\bprincipal\b",
    r"\bmanager\b",
    r"\bdirector\b",
    r"\bhead\b",
    r"\bvp\b",
    r"\bpresident\b",
    r"\bchief\b",
    r"\barchitect\b",
    r"\bexpert\b",
    r"\biii\b",
    r"\biv\b",
    r"\bv\b",
    r"\b3\b",
    r"\b4\b",
    r"\b5\b",
]
SENIOR_REGEX = re.compile("|".join(SENIOR_KEYWORDS), re.IGNORECASE)

# Non-Technical / Out-of-Scope Field Blocklist
NON_DATA_KEYWORDS = [
    r"\bsales\b",
    r"\baccount\s+executive\b",
    r"\bbusiness\s+development\b",
    r"\bbdr\b",
    r"\bsdr\b",
    r"\brecruiter\b",
    r"\btalent\s+acquisition\b",
    r"\bhuman\s+resources\b",
    r"\blegal\b",
    r"\bparalegal\b",
    r"\bcontent\s+writer\b",
    r"\bcopywriter\b",
    r"\bcustomer\s+success\b",
    r"\bcustomer\s+support\b",
    r"\baccount\s+manager\b",
    r"\bandroid\b",
    r"\bios\b",
    r"\bmobile\s+(?:engineer|developer|application)\b",
    r"\bfacilities\b",
    r"\bmarketing\s+(?:manager|coordinator|specialist|director|executive)\b",
    r"\b(?:bioinformatics|clinical\s+genomics|medical\s+science|life\s+sciences|wet\s+lab|chemistry|biology)\b",
]
NON_DATA_REGEX = re.compile("|".join(NON_DATA_KEYWORDS), re.IGNORECASE)

# Early Career Keywords
EARLY_CAREER_KEYWORDS = [
    r"\bintern\b",
    r"\binternship\b",
    r"\bco-op\b",
    r"\bgraduate\b",
    r"\bnew grad\b",
    r"\bentry level\b",
    r"\bjunior\b",
    r"\bjr\.?\b",
    r"\bapprentice\b",
    r"\buniversity\b",
    r"\bassociate\b",
    r"\bi\b",
    r"\b1\b",
]
EARLY_CAREER_REGEX = re.compile("|".join(EARLY_CAREER_KEYWORDS), re.IGNORECASE)

# Location: India cities and variations
INDIA_KEYWORDS = [
    r"\bindia\b",
    r"\bbengaluru\b",
    r"\bbangalore\b",
    r"\bpune\b",
    r"\bmumbai\b",
    r"\bhyderabad\b",
    r"\bdelhi\b",
    r"\bgurugram\b",
    r"\bgurgaon\b",
    r"\bnoida\b",
    r"\bchennai\b",
    r"\bkolkata\b",
    r"\bahmedabad\b",
]
INDIA_REGEX = re.compile("|".join(INDIA_KEYWORDS), re.IGNORECASE)

# Location: True Global Remote terms
GLOBAL_REMOTE_KEYWORDS = [
    r"\bremote\s*-\s*india\b",
    r"\bindia\s*-\s*remote\b",
    r"\banywhere\b",
    r"\bworldwide\b",
    r"\bglobal\b",
    r"^remote$",
]
GLOBAL_REMOTE_REGEX = re.compile("|".join(GLOBAL_REMOTE_KEYWORDS), re.IGNORECASE)

# Foreign Exclusion (reject remote roles explicitly bound to other zones)
FOREIGN_EXCLUSION_KEYWORDS = [
    r"\bus\b",
    r"\busa\b",
    r"\bunited states\b",
    r"\bemea\b",
    r"\blatam\b",
    r"\bapac\b",
    r"\bcanada\b",
    r"\beurope\b",
    r"\buk\b",
    r"\bunited kingdom\b",
    r"\bgermany\b",
    r"\bfrance\b",
    r"\baustralia\b",
]
FOREIGN_EXCLUSION_REGEX = re.compile("|".join(FOREIGN_EXCLUSION_KEYWORDS), re.IGNORECASE)


def is_early_career_job(title: str) -> bool:
    return bool(EARLY_CAREER_REGEX.search(title))


def is_target_domain_job(title: str) -> bool:
    clean_title = title.strip()
    if NON_DATA_REGEX.search(clean_title):
        return False
    if SENIOR_REGEX.search(clean_title):
        return False
    if not DATA_AI_REGEX.search(clean_title):
        return False
    return True


def is_eligible_location(location_str: str, is_remote: bool = False, country_code: str = "") -> bool:
    text = (location_str or "").strip()
    c_raw = (country_code or "").strip()
    c_code = c_raw.upper()

    if c_code in ("IN", "IND") or INDIA_REGEX.search(c_raw):
        return True

    if INDIA_REGEX.search(text):
        return True

    if FOREIGN_EXCLUSION_REGEX.search(text) or FOREIGN_EXCLUSION_REGEX.search(c_raw):
        return False

    if GLOBAL_REMOTE_REGEX.search(text):
        return True

    if is_remote and (not text or text.lower() in ("remote", "unknown", "not specified")):
        return True

    return False
