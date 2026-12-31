# Facebook Market AI Agent

A lightweight AI agent for researching Facebook Marketplace listings, inspecting seller information, and generating HTML reports from natural-language prompts.

## What this project does

This project connects a language model to a small set of marketplace research tools. A user provides a prompt in plain English, and the agent can:

- search Facebook Marketplace for relevant listings
- inspect a selected product in more detail
- fetch seller profile information
- summarize findings
- write a final HTML report to disk

Example use cases:

- find cheap study tables in Bengaluru
- compare used iPhones in Bangalore
- shortlist second-hand furniture under a budget
- review seller details before contacting them

A sample generated report is already included in the repository:

- `cheap_study_tables_bengaluru_report.html`

---

## Table of contents

- [What this project does](#what-this-project-does)
- [How it works](#how-it-works)
- [Architecture](#architecture)
- [Project structure](#project-structure)
- [Available tools](#available-tools)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the agent](#running-the-agent)
- [Example prompts](#example-prompts)
- [Manual test scripts](#manual-test-scripts)
- [Expected inputs and outputs](#expected-inputs-and-outputs)
- [Implementation notes](#implementation-notes)
- [Repository artifacts](#repository-artifacts)
- [Limitations](#limitations)
- [Safety and marketplace caution](#safety-and-marketplace-caution)
- [Suggested future improvements](#suggested-future-improvements)

---

## How it works

The project uses `pydantic-ai` to create a tool-enabled agent. The agent is instructed to behave like a Facebook Marketplace analyst.

High-level flow:

1. The user enters a natural-language request.
2. The agent interprets the request.
3. It calls a marketplace search tool.
4. It optionally inspects one or more listings in more detail.
5. It can fetch seller profile details using the seller ID found in product data.
6. It generates a final HTML report and saves it using the HTML writing tool.

The current system prompt explicitly requires the agent to use the `writeHTML` tool.

---

## Architecture

The codebase follows a simple layered structure:

### 1. Agent layer
Responsible for model configuration and streaming the final response.

- File: `facebook_market_ai_agent/agents/facebook_market_agent.py`

### 2. Prompt layer
Defines the system instructions that shape agent behavior.

- File: `facebook_market_ai_agent/prompts/facebook_market_prompt.py`

### 3. Tool layer
Exposes Python functions to the agent as callable tools.

- File: `facebook_market_ai_agent/tools/facebook_tools.py`

### 4. Service layer
Handles external API communication and data shaping.

- File: `facebook_market_ai_agent/services/facebook_service.py`

### 5. HTTP client layer
Wraps raw HTTP GET requests.

- File: `facebook_market_ai_agent/services/base_http_client.py`

### 6. CLI entry point
Runs the agent from the command line using the user prompt.

- File: `facebook_market_ai_agent/app.py`

---

## Project structure

```text
facebook-market-ai-agent/
├── facebook_market_ai_agent/
│   ├── __init__.py
│   ├── app.py
│   ├── agents/
│   │   ├── __init__.py
│   │   └── facebook_market_agent.py
│   ├── prompts/
│   │   ├── __init__.py
│   │   └── facebook_market_prompt.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── base_http_client.py
│   │   └── facebook_service.py
│   ├── tools/
│   │   ├── __init__.py
│   │   └── facebook_tools.py
│   ├── test_facebook_tools.py
│   └── test_writehtml_tool.py
├── cheap_study_tables_bengaluru_report.html
├── test_Ecom.html
├── test_product_details.json
├── test_products_search.json
├── test_profile_details.json
├── pyproject.toml
└── README.md
```

---

## Available tools

The agent currently has access to four tools.

### `searchMarketplaceForProducts(query, location)`
Searches Facebook Marketplace through the configured external SERP API.

Returns a simplified list containing fields such as:

- `title`
- `price`
- `listing_id`

It also stores the raw listing payload in an internal in-memory cache so that detailed lookup can happen later in the same run.

### `getMarketplaceProductDetails(listingId)`
Returns the cached detailed listing payload for a product previously found during search.

Typical fields in the sample data include:

- `listing_id`
- `title`
- `link`
- `price`
- `extracted_price`
- `location`
- `listed_at`
- `seller`
- `thumbnail`

### `getFacebookProfileDetails(profileId)`
Fetches seller profile information from the Facebook profile engine.

Typical fields in the sample data include:

- `name`
- `id`
- `url`
- `gender`
- `profile_picture`
- `about_details`

### `writeHTML(htmlStr, fileName)`
Writes HTML content to a file on disk.

This is the final step used to produce the analysis report.

---

## Installation

## Requirements

The repository currently declares these dependencies in `pyproject.toml`:

- Python `^3.14`
- `pydantic-ai`

From the actual source code, these are also needed at runtime:

- `requests`
- `python-dotenv`

### Using Poetry

```bash
poetry install
```

If the extra runtime dependencies are not already present in your environment:

```bash
poetry add requests python-dotenv
```

### Using pip

```bash
pip install pydantic-ai requests python-dotenv
```

---

## Configuration

Create a `.env` file in the repository root.

Example:

```env
SERP_BASE_URL=...
SERP_API_KEY=...
OPENAI_API_KEY=...
```

### Environment variables

#### `SERP_BASE_URL`
Base URL for the search API used by the service layer.

The code builds requests like:

```text
{SERP_BASE_URL}/search?...query params...
```

#### `SERP_API_KEY`
API key used for Facebook Marketplace and Facebook profile lookups.

#### `OPENAI_API_KEY`
Required by the configured `pydantic-ai` model backend:

```python
model = "openai:gpt-5.5"
```

---

## Running the agent

From the repository root:

```bash
python3 facebook_market_ai_agent/app.py "find cheap study tables in Bengaluru and create an HTML report"
```

Another example:

```bash
python3 facebook_market_ai_agent/app.py "analyse used iPhones in Bengaluru and generate a comparison report"
```

What happens when you run it:

- the prompt is passed into the agent
- the agent streams text output to stdout
- the agent calls tools as needed
- it is expected to create an HTML file using `writeHTML`

---

## Example prompts

Here are some prompt ideas that fit the current design:

### Budget furniture search
```text
Find cheap study tables in Bengaluru, inspect the best few options, and create an HTML report.
```

### Used phone comparison
```text
Search Facebook Marketplace for used iPhones in Bengaluru, compare price and seller info, and generate a report.
```

### Seller-focused review
```text
Find second-hand office chairs in Bangalore, check seller profiles where available, and summarize the safest-looking options in HTML.
```

### Bundle hunting
```text
Search for study table and chair sets in Bengaluru under ₹2000 and create an HTML shortlist.
```

---

## Manual test scripts

The repository includes two direct test scripts.

### 1. Marketplace tool test

```bash
python3 facebook_market_ai_agent/test_facebook_tools.py
```

This script:

- searches for iPhones in Bengaluru
- writes results to `test_products_search.json`
- fetches the first listing's cached details into `test_product_details.json`
- fetches seller profile details into `test_profile_details.json`

### 2. HTML writing tool test

```bash
python3 facebook_market_ai_agent/test_writehtml_tool.py
```

This writes a demo HTML page to:

- `test_Ecom.html`

This script is useful for verifying that the file-writing tool works independently of the marketplace workflow.

---

## Expected inputs and outputs

### Input
The main input is a plain-English prompt describing:

- what product to search for
- where to search
- what type of report or analysis to generate

Example:

```text
Find cheap study tables in Bengaluru and create a report with price, seller details, and recommendations.
```

### Intermediate output
During execution, the tools may return:

- a list of listing summaries
- a detailed product payload for a selected listing
- a seller profile payload

### Final output
The intended final deliverable is an HTML file saved locally.

The repository already contains one such example:

- `cheap_study_tables_bengaluru_report.html`

---

## API behavior

### Marketplace search request

`FacebookService.searchMarketplaceForProducts()` sends query params similar to:

- `engine=facebook_marketplace`
- `q=<query>`
- `location=<location>`
- `api_key=<SERP_API_KEY>`

### Seller profile request

`FacebookService.getFacebookProfile()` sends query params similar to:

- `engine=facebook_profile`
- `profile_id=<profileId>`
- `api_key=<SERP_API_KEY>`

### Data caching behavior

When marketplace search results are returned, the service stores each raw result in an internal dictionary keyed by `listing_id`.

That means:

- product detail lookup is fast after search
- no extra detail endpoint is currently needed for those items
- listing detail lookup only works inside the same running process

---

## Implementation notes

This README describes the project as it exists in the repository today.

### Agent configuration
The agent is currently created with:

```python
agent = Agent(
    model="openai:gpt-5.5",
    system_prompt=SYSTEM_PROMPT,
    tools=getTools()
)
```

### Streaming output
The main agent execution path uses streamed output:

```python
async with agent.run_stream(prompt) as result:
    async for token in result.stream_text(delta=True):
        print(token, end='')
```

### System prompt intent
The system prompt tells the model to:

- analyze Facebook Marketplace products
- get seller profile details
- create an HTML report
- use the `writeHTML` tool as a required step

---

## Repository artifacts

Several generated or sample files in the repository help explain the workflow.

### `cheap_study_tables_bengaluru_report.html`
A sample final report produced by the agent flow. It includes:

- summary cards
- listing table
- price-based recommendations
- seller information
- analyst notes

### `test_products_search.json`
Sample marketplace search output showing simplified listing summaries.

### `test_product_details.json`
Sample detailed listing payload for a selected product.

### `test_profile_details.json`
Sample seller profile lookup output.

### `test_Ecom.html`
A standalone demo page created by the HTML writer test script.

---

## Limitations

A few important limitations are visible from the current code.

### 1. Product detail lookup depends on prior search
`getMarketplaceProductDetails(listingId)` only works if that listing was already returned by `searchMarketplaceForProducts()` during the same process.

### 2. Package metadata is incomplete
`pyproject.toml` currently declares `pydantic-ai` but not all libraries imported by the code.

### 3. Imports are tightly coupled to the current execution style
The code uses imports such as:

- `from agents...`
- `from tools...`
- `from services...`

So execution may depend on running scripts in the project's current layout and context.

### 4. One error message path appears incorrect
In `FacebookService.getProductDetails()`, the fallback error references `productId` rather than `listingId`.

### 5. Model choice is hardcoded
The agent model is currently fixed to:

```python
openai:gpt-5.5
```

### 6. Report quality depends heavily on model reasoning
The agent can generate reports, but the consistency and quality of conclusions will vary depending on the prompt, model behavior, and available listing/profile data.

---

## Safety and marketplace caution

This project helps analyze listings, but it should not be treated as a guarantee of legitimacy or safety.

When using generated reports to make buying decisions, it is still wise to:

- inspect items physically before payment
- avoid large advance payments
- confirm exact dimensions and condition
- verify pickup location
- meet in safe/public places where possible
- be cautious with sellers whose profile/location details do not align with the listing

Seller profile information can be incomplete, limited, stale, or public-only.

---

## Suggested future improvements

Without changing the current intent of the project, these would be natural next steps:

- add all required dependencies to `pyproject.toml`
- make imports package-safe
- add typed response models for API payloads
- add better error handling and logging
- support richer ranking and scoring logic
- allow user-configurable output file names
- add HTML templates for different report formats
- support category, price, and trust-based filtering
- add automated tests around the service and tools
- persist reports and intermediate artifacts in a dedicated output folder

---

## Why this project is useful

This repository is a good prototype for AI-assisted resale-market research because it combines:

- natural-language interaction
- structured tool calling
- listing analysis
- seller lookup
- final report generation

That makes it useful for anyone experimenting with:

- AI shopping assistants
- marketplace intelligence workflows
- lead/research automation
- report generation from external APIs

---

## Quick summary

**Facebook Market AI Agent** is an early-stage marketplace analysis assistant that takes a user prompt, searches Facebook Marketplace via an external SERP API, looks up seller information, and produces an HTML report.

Its core strengths are:

- simple architecture
- tool-driven agent workflow
- human-readable report output
- practical sample artifacts already included in the repo
