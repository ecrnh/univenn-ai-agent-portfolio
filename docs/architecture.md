# Company Agent OS Architecture

## Goal

Company Agent OS is a prototype for an internal digital employee that monitors product and growth metrics, detects anomalies, generates decision reports, and asks for human validation before triggering follow-up workflows.

The goal is not to build a chatbot. The goal is to build an autonomous operating loop.

## Core Loop

```text
Data Source
→ Metric Analyzer
→ Anomaly Detector
→ Decision Engine
→ Report Generator
→ Human Approval
→ Action Workflow
→ Audit Log
```

## Components

### 1. Data Source

In the prototype, the system uses CSV and JSON demo data.

In a production version, this layer could be replaced with real APIs such as Amplitude, RevenueCat, Adjust, Meta Ads, and App Store Connect.

### 2. Metric Analyzer

Reads product and growth metrics such as revenue, subscriptions, churn rate, trial conversion, ad spend, CAC, and crashes.

### 3. Anomaly Detector

Compares recent performance with baseline performance and detects negative changes.

### 4. Decision Engine

Turns detected anomalies into business-level recommendations.

Example: if revenue drops while crashes and churn increase, the agent recommends opening an investigation workflow.

### 5. Report Generator

Creates a clear decision report for humans.

The report explains what changed, why it matters, severity, and recommended next action.

### 6. Human Approval

The agent should not take risky actions automatically.

It creates an approval request with three possible outcomes:

- approve
- reject
- needs more information

### 7. Action Workflow

If approved, the system can trigger follow-up actions such as creating a Linear issue, sending a Slack message, creating a Notion report, or notifying the product/growth team.

### 8. Audit Log

Every agent decision should be logged for trust, traceability, and accountability.

## Role of Python

Python is used as the decision and analysis layer.

It handles data loading, anomaly detection, decision logic, report generation, and approval request generation.

## Role of n8n

n8n is used as the orchestration layer.

It handles scheduled triggers, webhook triggers, API connections, messages, approvals, and external workflow routing.

## Human Validation Philosophy

The system should automate work without removing human judgment.

Low-risk actions can be automated.

High-risk actions should require approval.

This creates a balance between autonomy and control.

## MVP Scope

The first version will include:

- CSV demo metrics
- anomaly detector
- decision report
- approval request JSON
- audit log
- n8n workflow trigger

## Future Improvements

- connect real analytics APIs
- add Slack approval buttons
- add Langfuse observability
- add model-based root cause analysis
- add automatic Linear ticket creation
- add Streamlit dashboard