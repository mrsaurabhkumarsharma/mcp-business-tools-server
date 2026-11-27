# MCP Business Tools Server

An **MCP (Model Context Protocol) server** that connects business data in Google Sheets and the CRM to AI assistants. Instead of copying data into a chat, the assistant calls the server's tools to look things up and take simple actions.

> The source code is not public. This repository documents how the server works. A live walkthrough is available on request.

## Why MCP

MCP is an open standard that lets AI assistants use outside tools and data in a consistent way. One server can be used by any assistant that supports MCP.

## Features

- Exposes business data as **MCP tools** that an AI assistant can call
- **Google Sheets** tools: read reports, look up records, add rows
- **CRM** tools: look up leads and customers, check follow-up status
- Clear tool descriptions and input checks, so the assistant calls the right tool with valid data

## How it works

```
AI assistant (MCP client)
        |   tool call
        v
MCP business tools server
        |-- Sheets tools  ->  Google Sheets
        |-- CRM tools     ->  CRM
        v
Result back to the assistant  ->  answer for the user
```

## Tech stack

Model Context Protocol (MCP), Python, Google Sheets API, CRM API, JSON, LLM tool calling

## My role

I designed the tools, built the server and connected it to Sheets and the CRM.

## Related

- [AI follow-up agents](https://github.com/mrsaurabhkumarsharma/ai-followup-agents)
- [LangChain document Q&A](https://github.com/mrsaurabhkumarsharma/langchain-document-qa)

## Author

**Saurabh Kumar Sharma**, Automation Specialist  
[Portfolio](https://mrsaurabhkumarsharma.github.io) · [LinkedIn](https://www.linkedin.com/in/saurabh-sharma-7aa432416) · mrsaurabhkumarsharma@gmail.com
