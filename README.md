# Citizen Service Tracker

A simple Python application for tracking citizen requests.

## Features

- Citizen request lookup
- Request category management
- Basic SQLite integration

## Security

This repository is a deliberately vulnerable training lab.

It is used to demonstrate:
- Secret scanning
- Dependabot
- Dependency Review
- CodeQL
- SBOM
- SARIF

The demo API key is read from the `CITIZEN_API_KEY` environment variable.
The historical demo value is ignored by its exact Gitleaks fingerprint; real
exposed credentials must be revoked or rotated, not simply ignored.
