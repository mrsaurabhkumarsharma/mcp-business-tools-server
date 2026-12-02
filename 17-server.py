"""MCP business tools server (demo version with sample data).

Exposes business data - leads and a sales report - as MCP tools, so an AI
assistant can look things up and add simple records instead of the user
copy-pasting data into a chat.

This demo runs fully offline against the sample files in this repo
(leads.json, sales_report.csv). In production the same tools are backed by
Google Sheets and the CRM; only the data-access layer changes.

Run:
    pip install -r requirements.txt
    python server.py          # starts an MCP stdio server
    python demo_client.py     # calls the tools without an LLM, to preview
"""

from __future__ import annotations

import csv
import json
import uuid
from datetime import date
from pathlib import Path
from typing import Optional

from mcp.server.fastmcp import FastMCP

BASE_DIR = Path(__file__).resolve().parent
LEADS_FILE = BASE_DIR / "leads.json"
REPORT_FILE = BASE_DIR / "sales_report.csv"

VALID_LEAD_STATUSES = {"new", "contacted", "qualified", "won", "lost"}

mcp = FastMCP("business-tools")


# ---------- data helpers (swap these for Sheets/CRM calls in production) ----------

def _load_leads() -> list[dict]:
    return json.loads(LEADS_FILE.read_text(encoding="utf-8"))


def _save_leads(leads: list[dict]) -> None:
    LEADS_FILE.write_text(json.dumps(leads, indent=2, ensure_ascii=False), encoding="utf-8")


def _load_report() -> list[dict]:
    with REPORT_FILE.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ---------- tools ----------

@mcp.tool()
def list_leads(status: Optional[str] = None) -> list[dict]:
    """List leads from the CRM.

    Args:
        status: Optional filter - one of new, contacted, qualified, won, lost.
    """
    leads = _load_leads()
    if status:
        status = status.strip().lower()
        if status not in VALID_LEAD_STATUSES:
            raise ValueError(f"status must be one of {sorted(VALID_LEAD_STATUSES)}")
        leads = [l for l in leads if l["status"] == status]
    return leads


@mcp.tool()
def get_lead(lead_id: str) -> dict:
    """Get one lead by its id, for example 'L-1003'."""
    for lead in _load_leads():
        if lead["id"].lower() == lead_id.strip().lower():
            return lead
    raise ValueError(f"No lead with id {lead_id!r}")


@mcp.tool()
def add_lead(name: str, company: str, email: str, source: str, phone: str = "") -> dict:
    """Add a new lead to the CRM.

    Args:
        name: Contact person's name.
        company: Company name.
        email: Contact email.
        source: Where the lead came from, e.g. 'website', 'referral', 'exhibition'.
        phone: Optional phone number.
    """
    if "@" not in email:
        raise ValueError("email looks invalid")
    leads = _load_leads()
    lead = {
        "id": f"L-{uuid.uuid4().hex[:6].upper()}",
        "name": name.strip(),
        "company": company.strip(),
        "email": email.strip(),
        "phone": phone.strip(),
        "source": source.strip().lower(),
        "status": "new",
        "created_at": date.today().isoformat(),
        "last_followup_at": None,
        "next_followup_at": None,
        "notes": "",
    }
    leads.append(lead)
    _save_leads(leads)
    return lead


@mcp.tool()
def followup_summary() -> dict:
    """Count leads by status and list the ones due for a follow-up."""
    leads = _load_leads()
    by_status: dict[str, int] = {}
    due = []
    today = date.today().isoformat()
    for lead in leads:
        by_status[lead["status"]] = by_status.get(lead["status"], 0) + 1
        nxt = lead.get("next_followup_at")
        if nxt and nxt <= today and lead["status"] not in ("won", "lost"):
            due.append({"id": lead["id"], "name": lead["name"], "company": lead["company"], "next_followup_at": nxt})
    return {"total": len(leads), "by_status": by_status, "followups_due": due}


@mcp.tool()
def read_sales_report(region: Optional[str] = None) -> list[dict]:
    """Read rows of the sales report.

    Args:
        region: Optional region filter, e.g. 'North' or 'South'.
    """
    rows = _load_report()
    if region:
        rows = [r for r in rows if r["region"].lower() == region.strip().lower()]
    return rows


@mcp.tool()
def add_sales_row(day: str, region: str, product: str, units: int, revenue: float) -> dict:
    """Append one row to the sales report.

    Args:
        day: Date as YYYY-MM-DD.
        region: Sales region, e.g. 'North'.
        product: Product name.
        units: Units sold.
        revenue: Revenue in INR.
    """
    date.fromisoformat(day)  # validates the date, raises ValueError if bad
    row = {"date": day, "region": region.strip(), "product": product.strip(),
           "units": str(int(units)), "revenue": f"{float(revenue):.2f}"}
    with REPORT_FILE.open("a", newline="", encoding="utf-8") as f:
        csv.DictWriter(f, fieldnames=["date", "region", "product", "units", "revenue"]).writerow(row)
    return row


if __name__ == "__main__":
    mcp.run()  # stdio transport, ready for any MCP client
