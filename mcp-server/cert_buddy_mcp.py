"""cert-buddy-mcp -- a teaching MCP server for SC-100 Cert Buddy.

Built on the official Model Context Protocol Python SDK (FastMCP). It is a
local, no-network study server that showcases the three core MCP primitives in
one place:

  * tools     -- model-callable actions (score_answer, validate_item, next_question,
                 grade_lab)
  * resources -- read-only context (certbuddy://domains, certbuddy://progress,
                 certbuddy://bank/{domain})
  * prompts   -- user-invocable templates that surface as slash commands in
                 Claude Code (/quiz, /exam, /case_study)

It also includes ONE optional tool, generate_item, that calls Claude through the
Anthropic Python SDK to author a fresh practice item. That tool activates only
when ANTHROPIC_API_KEY is set; without a key the server still runs and the other
primitives work, so the repository always clones-and-runs.

GROUNDING NOTE: This server is the interaction and scoring layer. The source of
truth for SC-100 facts remains Microsoft Learn, reached through the
mslearn MCP server. Every item in data/question-bank.json carries
Microsoft Learn references, and the agent grounds new content at Microsoft Learn
first, per the Microsoft Worldwide Learning (WWL) exam-writing rules.

Run it standalone for development:
    python3 -m pip install -r requirements.txt
    python3 cert_buddy_mcp.py           # stdio transport

Claude Code launches it automatically via .mcp.json (server id: cert-buddy).
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

# --- Data layer -----------------------------------------------------------
HERE = Path(__file__).parent
BANK_PATH = HERE / "data" / "question-bank.json"

# SC-100 exam blueprint (skills measured as of October 21, 2026). Weights come
# from the public study guide; the keys match
# .claude/skills/_references/sc100-objective-domain.md.
DOMAINS: dict[str, dict[str, Any]] = {
    "best-practices": {
        "id": "best-practices",
        "title": "Design solutions that align with security best practices and priorities",
        "weight": "20-25%",
    },
    "secops-identity": {
        "id": "secops-identity",
        "title": "Design security operations, identity, and compliance capabilities",
        "weight": "25-30%",
    },
    "infrastructure": {
        "id": "infrastructure",
        "title": "Design security solutions for infrastructure",
        "weight": "25-30%",
    },
    "apps-data": {
        "id": "apps-data",
        "title": "Design security solutions for applications and data",
        "weight": "20-25%",
    },
}

# Framework alignment vocabulary. Mirrors
# .claude/skills/_references/sc100-framework-alignment.md: MCRA December 2026
# anchors and the MCSB v2 control catalog (domain prefix -> highest control
# number). Keep the two in sync when Microsoft publishes a new release.
MCRA_ANCHORS: frozenset[str] = frozenset({
    "MCRA-SAF", "MCRA-BESTPRACTICE", "MCRA-RAMP", "MCRA-ZEROTRUST",
    "MCRA-CRITICALASSETS", "MCRA-ATTACKCHAIN", "MCRA-CAPABILITIES", "MCRA-ROLES",
    "MCRA-AI", "MCRA-ACCESS", "MCRA-IDGOV", "MCRA-SECOPS", "MCRA-DATA",
    "MCRA-OT", "MCRA-MULTICLOUD", "MCRA-DEVSECOPS",
})
MCSB_V2_CONTROLS: dict[str, int] = {
    "NS": 10, "IM": 8, "PA": 8, "DP": 8, "AM": 5, "LT": 7,
    "IR": 7, "PV": 7, "ES": 3, "BR": 4, "DS": 7, "AI": 7,
}


def _framework_issues(framework: Any) -> list[str]:
    """Check an item's MCRA anchors and MCSB v2 control IDs against the vocabulary."""
    if not isinstance(framework, dict):
        return ["Add a framework object with 'mcra' (MCRA anchors) and 'mcsb' (MCSB v2 control IDs)."]
    issues: list[str] = []
    mcra = framework.get("mcra")
    if not isinstance(mcra, list) or not 1 <= len(mcra) <= 3:
        issues.append("framework.mcra must list one to three MCRA anchors.")
    else:
        for anchor in mcra:
            if anchor not in MCRA_ANCHORS:
                issues.append(f"Unknown MCRA anchor '{anchor}'; use one from sc100-framework-alignment.md.")
    mcsb = framework.get("mcsb")
    if not isinstance(mcsb, list) or not 1 <= len(mcsb) <= 4:
        issues.append("framework.mcsb must list one to four MCSB v2 control IDs.")
    else:
        for control in mcsb:
            match = re.fullmatch(r"([A-Z]{2})-(\d+)", str(control))
            if not match or not 1 <= int(match.group(2)) <= MCSB_V2_CONTROLS.get(match.group(1), 0):
                issues.append(f"'{control}' is not an MCSB v2 control ID (for example PA-2 or DP-4).")
    return issues


# In-memory progress. A production build would persist this; for a teaching
# server we keep it in process so the progress resource has something honest
# to report during a session.
_PROGRESS: dict[str, dict[str, int]] = {
    key: {"seen": 0, "correct": 0} for key in DOMAINS
}


def _load_bank() -> list[dict[str, Any]]:
    """Load the original practice-item bank. Returns [] when the file is absent."""
    try:
        return json.loads(BANK_PATH.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"question-bank.json is not valid JSON: {exc}") from exc


def _get_item(item_id: int) -> dict[str, Any] | None:
    for item in _load_bank():
        if item.get("id") == item_id:
            return item
    return None


mcp = FastMCP("cert-buddy")

# --- Tools ----------------------------------------------------------------


@mcp.tool()
def score_answer(item_id: int, chosen: str) -> dict[str, Any]:
    """Grade a chosen letter (A-D) against a bank item.

    Returns whether the choice is correct plus the per-choice rationale, and
    updates in-memory progress for the item's domain. Use this to evaluate a
    learner's answer after they commit to a choice.
    """
    item = _get_item(item_id)
    if item is None:
        return {"isError": True, "message": f"No item with id {item_id}."}
    chosen = chosen.strip().upper()
    if chosen not in {"A", "B", "C", "D"}:
        return {"isError": True, "message": "chosen must be one of A, B, C, D."}

    correct = item["answer"]
    domain = item.get("domain", "unassigned")
    _PROGRESS.setdefault(domain, {"seen": 0, "correct": 0})
    _PROGRESS[domain]["seen"] += 1
    if chosen == correct:
        _PROGRESS[domain]["correct"] += 1

    return {
        "correct": chosen == correct,
        "chosen": chosen,
        "answer": correct,
        "rationale": item["rationale"],
        "references": item.get("references", []),
        # Revealed only after the learner answers: an MCSB control title can
        # give away the answer, so next_question never returns this.
        "framework": item.get("framework", {}),
    }


@mcp.tool()
def validate_item(item: dict[str, Any]) -> dict[str, Any]:
    """Validate a practice item against SC-100 and WWL structural rules.

    Returns a STRUCTURED list of issues rather than prose, so an agentic loop
    can read the issues and repair the item. An empty issues list means valid.
    This is the structured-error pattern the repair step depends on.

    It also checks the framework alignment tags: one to three MCRA anchors and
    one to four MCSB v2 control IDs, from the vocabulary in
    .claude/skills/_references/sc100-framework-alignment.md.

    Stems are scenario-first, so the WWL question-sentence rules apply to the
    final sentence only. "do" is banned as an auxiliary ("Which service do you
    use?") but allowed as the main verb ("What should you do?").
    """
    issues: list[str] = []
    stem = str(item.get("stem", "")).strip()
    choices = item.get("choices", {})
    if not isinstance(choices, dict) or set(choices) != {"A", "B", "C", "D"}:
        issues.append("Item must have exactly four choices keyed A, B, C, D.")
    if item.get("answer") not in {"A", "B", "C", "D"}:
        issues.append("answer must be one of A, B, C, D.")
    if not stem.endswith("?"):
        issues.append("Stem must be a question ending in '?'.")
    # Final sentence: the text after the last sentence-ending punctuation.
    question = re.split(r"(?<=[.?!])\s+", stem)[-1] if stem else ""
    if not re.match(r"(What|Which)\b", question):
        issues.append("Question sentence must begin with 'What' or 'Which' (WWL).")
    if not re.search(r"\bshould\b", question, re.IGNORECASE):
        issues.append("Question sentence must use 'should' as the auxiliary (WWL).")
    for banned in ("can", "must", "might", "may", "would"):
        if re.search(rf"\b{banned}\b", question, re.IGNORECASE):
            issues.append(f"Question uses banned auxiliary '{banned}'; use 'should' (WWL).")
    if re.search(r"\b(do|does|did)\s+(you|we|they|i|the|a|an)\b", question, re.IGNORECASE):
        issues.append("Question uses 'do' as an auxiliary; use 'should' (WWL).")
    rationale = item.get("rationale", {})
    if isinstance(choices, dict) and set(rationale) != set(choices):
        issues.append("Provide a rationale for every choice.")
    issues.extend(_framework_issues(item.get("framework")))
    return {"valid": not issues, "issues": issues}


@mcp.tool()
def next_question(domain: str = "") -> dict[str, Any]:
    """Return the next practice item, Phase 1 only (stem and choices).

    Picks from the requested domain, or rotates across the bank when no domain
    is given. The correct answer and rationale are withheld on purpose; call
    score_answer after the learner commits to a choice.
    """
    bank = _load_bank()
    if not bank:
        return {"isError": True, "message": "Question bank is empty."}
    pool = [i for i in bank if not domain or i.get("domain") == domain]
    if not pool:
        return {"isError": True, "message": f"No items for domain '{domain}'."}
    if domain:
        seen = _PROGRESS.get(domain, {}).get("seen", 0)
    else:
        seen = sum(p["seen"] for p in _PROGRESS.values())
    item = pool[seen % len(pool)]
    return {
        "id": item["id"],
        "domain": item["domain"],
        "objective": item.get("objective", ""),
        "stem": item["stem"],
        "choices": item["choices"],
        "note": "Phase 1 only. Call score_answer with your chosen letter to reveal the answer.",
    }


@mcp.tool()
def generate_item(domain: str = "secops-identity", topic: str = "") -> dict[str, Any]:
    """Author a fresh SC-100 item with Claude (optional, needs ANTHROPIC_API_KEY).

    This is the Anthropic-SDK showcase. When ANTHROPIC_API_KEY is set, it asks
    Claude to write one original, WWL-styled item as JSON. When the key is
    absent, it returns a clear, non-failing message so the server still runs.
    """
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return {
            "isError": True,
            "message": "generate_item needs ANTHROPIC_API_KEY. The rest of the "
            "server runs without it; set the key to enable live authoring.",
        }
    try:
        import anthropic  # imported lazily so the dependency stays optional
    except ImportError:
        return {"isError": True, "message": "Install the 'anthropic' package to use generate_item."}

    client = anthropic.Anthropic(api_key=api_key)
    system = (
        "You are an SC-100 (Microsoft Cybersecurity Architect) exam item writer. "
        "Write ONE original, expert-level multiple-choice item as strict JSON "
        "with keys: domain, objective, stem, choices (A-D), answer, rationale "
        "(A-D), references, framework. framework is an object with 'mcra' (one "
        "to three anchors from: " + ", ".join(sorted(MCRA_ANCHORS)) + ") and "
        "'mcsb' (one to four Microsoft cloud security benchmark v2 control IDs, "
        "for example PA-2, DP-4, or AI-4; never v1 numbering). The correct "
        "answer satisfies the primary MCSB control, and the scenario reflects "
        "the primary MCRA anchor (December 2026 release). The scenario forces an architect decision: "
        "recommend, prioritize, evaluate, map, or select, aligned to Zero Trust, "
        "MCRA, MCSB, CAF, or WAF. The final sentence of the stem is a question "
        "ending in '?' that starts with What or Which and uses 'should'. No "
        "contractions. Current Microsoft product names only (Microsoft Entra ID, "
        "Microsoft Defender for Cloud, Microsoft Sentinel, Microsoft Defender "
        "XDR, Microsoft Purview). State any license or plan the correct answer "
        "depends on. Ground claims in Microsoft Learn and cite learn.microsoft.com "
        "URLs. Output JSON only, with no code fences."
    )
    if domain not in DOMAINS:
        return {"isError": True, "message": f"domain must be one of {sorted(DOMAINS)}."}
    user = f"Domain: {DOMAINS[domain]['title']}. Topic focus: {topic or 'any in-scope objective'}."
    # Server-side fallback re-runs a declined request on a fallback model in
    # the same call; "default" routes by refusal category.
    message = client.beta.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    if message.stop_reason == "refusal":
        return {"isError": True, "message": "The model declined to write this item. Try a different topic."}
    text = "".join(block.text for block in message.content if block.type == "text").strip()
    try:
        return {"item": json.loads(text)}
    except json.JSONDecodeError:
        return {"isError": True, "message": "Model did not return valid JSON.", "raw": text}


@mcp.tool()
def grade_lab(answer_key: dict[str, Any], submission: dict[str, Any]) -> dict[str, Any]:
    """Grade a lab submission against a canonical answer key.

    answer_key follows labs/README.md: a total_points integer and a checks list
    of {id, description, expected, accept?, points, hands_on?, requires_license?}.
    submission maps each check id to the learner's answer. A submitted value
    passes when it matches expected or any value in accept. When submission
    contains "_path": "design-only", checks marked hands_on are left out of the
    score; with "_path": "no-license", checks marked requires_license are left
    out. Comparison is case-insensitive and trimmed, so the grading stays
    transparent and easy to audit and extend.
    """
    checks = answer_key.get("checks", [])
    if not isinstance(checks, list) or not checks:
        return {"isError": True, "message": "answer_key.checks must be a non-empty list."}

    def _norm(value: Any) -> str:
        return str(value).strip().casefold()

    path = str(submission.get("_path", "")).strip().casefold()
    no_license = path == "no-license"
    design_only = path == "design-only"

    results: list[dict[str, Any]] = []
    skipped: list[str] = []
    skipped_hands_on: list[str] = []
    earned = 0
    possible = 0
    for check in checks:
        cid = check.get("id")
        if design_only and check.get("hands_on"):
            skipped_hands_on.append(cid)
            continue
        if no_license and check.get("requires_license"):
            skipped.append(cid)
            continue
        points = int(check.get("points", 0))
        possible += points
        submitted = submission.get(cid)
        accepted = {_norm(check.get("expected"))}
        accepted.update(_norm(a) for a in check.get("accept", []) or [])
        passed = submitted is not None and _norm(submitted) in accepted
        if passed:
            earned += points
        results.append({
            "id": cid,
            "description": check.get("description", ""),
            "expected": check.get("expected"),
            "submitted": submitted,
            "points": points,
            "passed": passed,
            "mcsb": check.get("mcsb"),
        })

    partial = no_license or design_only
    total = possible if partial else (answer_key.get("total_points") or possible)
    percent = round(100 * earned / total, 1) if total else 0.0
    return {
        "earned_points": earned,
        "total_points": total,
        "percent": percent,
        "passed_count": sum(1 for r in results if r["passed"]),
        "check_count": len(results),
        "skipped_requires_license": skipped,
        "skipped_hands_on": skipped_hands_on,
        "framework": answer_key.get("framework", {}),
        "results": results,
    }


# --- Resources ------------------------------------------------------------


@mcp.resource("certbuddy://domains")
def domains_resource() -> str:
    """The SC-100 exam blueprint: the four domains and their weights."""
    return json.dumps(list(DOMAINS.values()), indent=2)


@mcp.resource("certbuddy://progress")
def progress_resource() -> str:
    """In-session progress: items seen and correct, per domain."""
    return json.dumps(_PROGRESS, indent=2)


@mcp.resource("certbuddy://bank/{domain}")
def bank_resource(domain: str) -> str:
    """The Phase-1 view (no answers) of the question bank for one domain."""
    items = [
        {k: v for k, v in i.items() if k not in {"answer", "rationale"}}
        for i in _load_bank()
        if i.get("domain") == domain
    ]
    return json.dumps(items, indent=2)


# --- Prompts (surface as slash commands in Claude Code) -------------------


@mcp.prompt()
def quiz(domain: str = "") -> str:
    """Start a two-phase quiz on an SC-100 domain."""
    where = f"the '{domain}' domain" if domain else "a weighted mix of all four domains"
    return (
        f"Quiz me on {where}. Call next_question to get one item, show me the "
        "stem and choices only, wait for my answer, then call score_answer and "
        "reveal the rationale with Microsoft Learn references."
    )


@mcp.prompt()
def exam(count: int = 5) -> str:
    """Run a short mock exam of N items with an end summary."""
    return (
        f"Give me a {count}-item SC-100 mock exam. For each item call "
        "next_question, collect my answer, then score_answer. Track a running "
        "score and finish with a per-domain summary and what to review next."
    )


@mcp.prompt()
def case_study(domain: str = "mixed", questions: int = 5) -> str:
    """Run an SC-100 exam-style case study: a company brief, then N questions."""
    focus = "questions drawn from at least three domains" if domain in ("", "mixed") else f"the '{domain}' domain"
    return (
        f"Run an SC-100 case study with {questions} questions focused on {focus}. "
        "Ground the scenario in Microsoft Learn, present the company brief once "
        "(overview, existing environment, problem statements, planned changes, "
        "business requirements, numbered technical and security requirements), "
        "then ask each question in two phases: stem and choices only, wait for "
        "my answer, then reveal the rationale citing requirement numbers and "
        "Microsoft Learn references. Finish with a score and what to review."
    )


if __name__ == "__main__":
    # stdio transport: Claude Code speaks to this over stdin/stdout.
    mcp.run()
