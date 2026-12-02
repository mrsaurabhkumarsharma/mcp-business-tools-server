# MCP Business Tools Server

An **MCP (Model Context Protocol) server** that connects business data to AI assistants. Instead of copying data into a chat, the assistant calls the server's tools to look things up and take simple actions.

The code in this repository is a **clean demo version** that runs fully offline against sample data (`leads.json`, `sales_report.csv`). All names, companies and figures are fictional. The production version uses the same tool design backed by the Google Sheets API and a CRM.

## Why MCP

MCP is an open standard that lets AI assistants use outside tools and data in a consistent way. One server can be used by any assistant that supports MCP.

## Features

- Exposes business data as **MCP tools** that an AI assistant can call
- **Lead tools**: list and look up leads, add a lead, get a follow-up summary
- **Sales report tools**: read report rows (with a region filter), append a row
- Input validation on every tool, so the assistant calls the right tool with valid data

## Tools exposed

| Tool | What it does |
| --- | --- |
| `list_leads` | List leads, optionally filtered by status |
| `get_lead` | Get one lead by id |
| `add_lead` | Add a new lead (validated) |
| `followup_summary` | Counts by status plus follow-ups due today |
| `read_sales_report` | Read sales rows, optionally by region |
| `add_sales_row` | Append a row to the sales report |

## How it works

```
AI assistant (MCP client)
        |   tool call
        v
MCP business tools server
        |-- lead tools    ->  leads.json        (CRM in production)
        |-- report tools  ->  sales_report.csv  (Google Sheets in production)
        v
Result back to the assistant  ->  answer for the user
```

## Run it

```bash
pip install -r requirements.txt
python demo_client.py   # calls the tools directly, no LLM needed
python server.py        # starts the MCP stdio server for any MCP client
```

## Tech stack

Model Context Protocol (MCP), Python, FastMCP, JSON, CSV. Production version: Google Sheets API, CRM API, LLM tool calling.

## Related

- [AI follow-up agents](https://github.com/mrsaurabhkumarsharma/ai-followup-agents)
- [LangChain document Q&A](https://github.com/mrsaurabhkumarsharma/langchain-document-qa)

## Author

**Saurabh Kumar Sharma**, Automation Specialist  
[Portfolio](https://mrsaurabhkumarsharma.github.io) · [LinkedIn](https://www.linkedin.com/in/saurabh-sharma-7aa432416) · mrsaurabhkumarsharma@gmail.com
