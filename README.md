# Zunmera Autonomous Sales

**Turn missed opportunities into business.**

Zunmera is an AI-assisted sales and business-operations platform in development. It is being built to help businesses organise customer enquiries, keep customer context connected to operational workflows, and move routine sales work forward with appropriate human oversight.

This repository is the **public product showcase** for Zunmera. The complete application source code remains in a private development repository. This repository may include small, isolated code examples that have been reviewed separately; they are not the full application.

## The problem

Many small businesses receive customer enquiries through messaging and other digital channels, but the work that follows is fragmented:

- Customer details and conversation history are difficult to keep together.
- Follow-ups can be delayed or forgotten.
- Product, order, booking and customer records may live in separate workflows.
- Owners and staff repeat routine coordination work.

Zunmera is designed to connect customer context with the operational steps needed to progress a sale.

## Product direction

The intended journey is:

**Enquiry → Understand → Qualify → Recommend → Follow up → Booking or order → Human fulfilment**

The long-term direction is an AI sales assistant that can use approved business information and authorised workflows, while escalating exceptions and leaving important decisions under business control.

## Product areas

The current development foundation includes workspace-oriented areas for:

- Customer and lead management
- Conversations and inbox workflows
- Products, inventory and orders
- Bookings and scheduling
- Follow-up and automation foundations
- AI assistant configuration and provider foundations
- Business insights and workspace administration

Feature availability varies by environment. Some integrations and autonomous actions remain in development or require external provider setup and validation.

## Architecture at a glance

- **Application:** Python and Flask
- **Frontend:** HTML, CSS and JavaScript
- **Data:** SQLite for isolated development/testing and Turso/libSQL for hosted database workflows
- **AI providers:** Provider abstraction with optional Gemini and OpenAI integrations
- **Deployment:** Vercel-oriented deployment configuration
- **Quality:** Automated Python regression and integration tests

See [Architecture](ARCHITECTURE.md) for the system overview and [Security & release status](SECURITY.md) for current boundaries.

## Reviewed code example

A small [WhatsApp configuration validation example](examples/whatsapp-configuration/) demonstrates fail-closed configuration checks and synthetic unit tests. It does not activate WhatsApp or send messages. The complete application source remains private.

## Current stage

**Pre-commercial product development.**

The product is being developed and validated. This public showcase does not claim paying customers, revenue, production-scale performance, or fully autonomous end-to-end sales execution.

External channel activation, provider configuration, production readiness and supervised pilot validation are separate release gates. A working local or automated test does not by itself establish that a production integration is live.

## Demonstration

A product walkthrough and editable presentation can be shared directly with interested partners. This repository contains product documentation and selected, separately reviewed examples, not the complete private application.

## Earlier prototype

The repository retains an earlier contractor lead-recovery case study as evidence of the product's evolution. It describes a narrower roofing-contractor workflow and should not be mistaken for the full current Autonomous Sales product.

[Read the earlier contractor case study](./Zunmera_Case_Study.pdf).

## Built by

**Gbemi Agboola**  
Software Engineer & GTM Engineer  
Nigeria

[GitHub profile](https://github.com/gbemi404)
