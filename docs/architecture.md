# Architecture

## Approach: modular monolith

One FastAPI backend with isolated domain modules is the right starting point. Microservices would add operational complexity before the product has independent scaling needs.

## Components
- Next.js: public pages, catalog UI, admin UI, AI chat UI.
- FastAPI: API, business rules, authorization and integrations.
- PostgreSQL: source of truth for catalog, variants, sources, calculations and CRM.
- AI agent: orchestrates explicit backend tools; it does not invent specifications or perform financial calculations itself.

## Domain modules
- catalog: makes, models, generations, variants, specifications, sources.
- calculator: versioned rules, fees, logistics and calculation snapshots.
- ai_agent: conversation orchestration and tool contracts.
- crm: leads, customer notes and pipeline.
- users: identity, roles and permissions.
- integrations: external data providers and exchange rates.

## Vehicle data model (target)
Separate VehicleMake -> VehicleModel -> VehicleGeneration -> VehicleVariant.
Variant-level fields include engine, power, gearbox, drivetrain, fuel, body style, market and model-year range. Unknown values are nullable. Every sourced specification should carry source reference, checked_at and verification status.

## Correctness and safety
- All money calculations are deterministic, versioned and unit-tested.
- AI output distinguishes sourced facts from estimates and unknowns.
- No automatic purchases, payments or binding transaction commitments.
- Record sensitive business actions in an audit log.
- Secrets are environment variables and never committed.
