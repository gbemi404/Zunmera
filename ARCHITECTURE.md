# Zunmera architecture overview

This document describes the current product architecture at a high level. It is an overview, not a deployment guide or a claim that every integration is live.

## Product model

Zunmera is organised around a workspace that brings customer context and business operations together.

```mermaid
flowchart TD
    C[Customer enquiry] --> I[Conversation / channel layer]
    I --> W[Workspace application]
    W --> L[Customer and lead records]
    W --> B[Business context and rules]
    W --> P[Products, inventory and orders]
    W --> A[Bookings and scheduling]
    W --> F[Follow-up and automation]
    W --> AI[AI provider abstraction]
    AI --> H[Suggested or authorised next step]
    H --> W
    W --> T[Staff review and fulfilment]
```

## Main layers

### 1. Application layer

A Python/Flask application serves the web interface and workspace endpoints. The frontend is built with HTML, CSS and JavaScript.

### 2. Workspace and business services

The application separates key business areas into services and modules, including:

- Workspace onboarding and membership
- Customer and lead records
- Conversations and channel workflows
- Product catalogue and inventory
- Orders
- Bookings and availability
- Follow-up and automation
- Billing and insights

### 3. Data layer

The project uses SQLite for isolated local/test workflows and Turso/libSQL for hosted database workflows. Tenant and workspace boundaries are part of the application and data-access design.

Database migrations are handled through explicit migration and release procedures; a successful local test is not evidence that a production database has been migrated.

### 4. AI layer

The AI layer is provider-independent. Optional provider integrations are configured server-side. AI availability is controlled by trusted deployment configuration and budget/entitlement checks.

The intended operating pattern is:

1. Resolve the workspace and business context.
2. Apply deterministic routing and policy checks.
3. Check whether an AI operation is enabled and within its configured limits.
4. Request a provider response where permitted.
5. Validate the response and keep state-changing operations behind application rules.
6. Escalate or fall back when the provider is unavailable, limits are reached or the request is uncertain.

AI-generated suggestions are not equivalent to a completed business action. The system of record remains authoritative for bookings, orders, payment state and other consequential outcomes.

### 5. Channel and integration layer

The codebase contains channel abstractions and WhatsApp Cloud API webhook/delivery foundations. External provider activation depends on separate credentials, callback configuration, environment controls and live acceptance testing.

A local or simulated integration test does not mean a production WhatsApp connection is active.

## Technology

| Area | Technology |
| --- | --- |
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite, Turso/libSQL |
| AI integrations | Gemini and OpenAI provider foundations |
| Deployment | Vercel-oriented configuration |
| Testing | Python unittest-based test suites |

## Current limitations

- The product is pre-commercial.
- End-to-end autonomous sales execution is still being developed and validated.
- External channel and provider activation must be verified independently in the target environment.
- Production performance, conversion lift and revenue impact have not been established through customer pilots.

For security and release boundaries, see [SECURITY.md](SECURITY.md).
