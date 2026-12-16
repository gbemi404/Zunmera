# Security and release status

Last reviewed: 16 December 2026  
Scope: public showcase plus a narrow, read-only review of selected private-branch files for the published example.

## Public repository scope

This repository is a product showcase with a small, isolated WhatsApp configuration-validation example. This release review covers the exact new example files and changes on this branch. Existing public assets, including the earlier contractor case-study PDF, were not re-audited as part of this source-sample review.

The complete application source remains in a private development repository.

## Reviewed example

The example under `examples/whatsapp-configuration/` contains only:
- A Python standard-library configuration validator.
- Unit tests using synthetic placeholder values.
- Documentation explaining its limited scope.

The validator does not contact Meta, send messages, receive webhooks, access a database, or log configuration values. The sample is not evidence that a live WhatsApp integration is configured or operational.

## Review observations and limits

The selected private development branch tree was inspected for obvious secret-bearing file names. A targeted content check was performed on the example files and selected related files for common credential patterns, personal email addresses and local user paths.

No live credential or personal/customer data was identified in the exact example files selected for publication. This is a limited review, not a complete secret audit. It does not establish that all private branches, all Git history, workflow logs, deployment settings, or unrelated files are free of secrets.

## Existing safeguards described by the project

The development documentation and tests describe safeguards including:

- Server-side secret configuration rather than returning provider keys through workspace APIs.
- Feature flags and fail-closed defaults for optional live AI and messaging providers.
- Workspace/tenant-scoped data access and authorization checks.
- CSRF protection for authenticated state-changing workspace requests.
- Signed webhook verification for the WhatsApp webhook boundary.
- Explicit migration and staging release gates rather than automatic production schema changes.
- Human escalation and controlled handling of uncertain provider outcomes.

These are design and implementation claims from the project materials; they are not a substitute for an independent penetration test or a fresh production security assessment.

## Before publishing the complete application source

Do not change the private application repository to public until all of the following are completed:

- [ ] Scan the complete private Git history and every branch for secrets and sensitive data.
- [ ] Rotate any credential that has ever been committed, even if the file was later deleted.
- [ ] Review GitHub Actions workflows, logs, repository variables and environment-scoped secrets.
- [ ] Confirm that environment files, local databases, logs, backups, customer exports and local state are excluded.
- [ ] Review screenshots, fixtures, test data and documentation for personal or customer information.
- [ ] Review third-party licences and remove proprietary or unapproved dependencies/assets.
- [ ] Confirm the complete public release snapshot passes its documented test suite.
- [ ] Have a maintainer review the exact public diff before changing the private repository's visibility.

## Public commit history

The public `main` branch was rebuilt on 16 December 2026 with GitHub's generated `noreply` commit identity after an email address appeared in earlier commit metadata. The previous commit chain is no longer part of the current `main` history. GitHub may retain unreachable objects, cached pages, or copies in other systems; this operation cannot guarantee erasure of every historical copy.

Future commits should keep GitHub's private-email and push-blocking settings enabled.

## Reporting

Do not publish credentials or personal/customer data in an issue. Contact the maintainer privately through the GitHub profile for a sensitive security report.

## Release statement

Zunmera is in pre-commercial development. This repository intentionally publishes only documentation and separately reviewed examples. No claim of completed independent security certification is made.
