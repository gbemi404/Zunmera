# Security and release status

Last reviewed: 16 December 2026  
Scope: public product showcase and a metadata-level review of the private development repository's selected branch snapshot.

## Public repository scope

This repository is a documentation-only product showcase. It does not contain the private application source, deployment credentials, production database, or customer records.

The application source remains private while the full release review is completed.

## Review observations

The private development branch contains application code, tests, deployment workflows, operational runbooks and provider integration foundations. The inspected branch tree did not show tracked files named as environment files, local database files, private-key files or certificate files.

That observation is **not** a complete secret audit. It does not prove that credentials were never committed in earlier Git history, in other branches, in workflow logs, or in external deployment settings.

The selected branch also contains local-development support files and internal implementation notes. Those should not be copied into a public repository without a separate review.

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

## Before publishing application source

Do not change the private application repository to public until all of the following are completed:

- [ ] Scan the complete Git history and every branch for secrets and sensitive data.
- [ ] Rotate any credential that has ever been committed, even if the file was later deleted.
- [ ] Review GitHub Actions workflows, logs, repository variables and environment-scoped secrets.
- [ ] Confirm that environment files, local databases, logs, backups, customer exports and local state are excluded.
- [ ] Review screenshots, fixtures, test data and documentation for personal or customer information.
- [ ] Review third-party licences and remove proprietary or unapproved dependencies/assets.
- [ ] Confirm the public branch is the intended release snapshot and passes its documented test suite.
- [ ] Have a maintainer review the exact public diff before changing repository visibility.

## Reporting

Do not publish credentials or personal/customer data in an issue. Contact the maintainer privately through the GitHub profile for a sensitive security report.

## Release statement

Zunmera is in pre-commercial development. This repository intentionally presents the product and its architecture without exposing the private application source. No claim of completed independent security certification is made.
