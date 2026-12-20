# Changelog

This file records changes specific to [Geek-MD/watchtower](https://github.com/Geek-MD/watchtower).
This fork is under development. For changes before v1.7.2, see the
[original project](https://github.com/containrrr/watchtower/releases).

Versions follow `MAJOR.MINOR.PATCH`. Use `Added`, `Changed`, `Fixed`, and `Removed`
to organize release notes. The workflow uses the exact section matching the tag
and `VERSION`.

## [Unreleased]

### Added

- Generic `.env` template for Watchtower labels, Telegram credentials, and timezone.
- Documentation for private `.env.local` configuration, excluded from Git and Docker build contexts.

### Changed

- The standalone Compose example now uses daily checks, label-based updates, image cleanup,
  lifecycle hooks, Telegram notifications, restart-always behavior, and a named Watchtower network.
- The default Compose label enables updates for Watchtower itself.

## [1.7.4]

### Added

- Docker Hub publishing to `edisonmontes/watchtower` for linux/amd64 and linux/arm64.
- Manual development builds tagged `dev`, version tags for published GitHub releases,
  and `latest` updates only for stable releases.
- Credential checks before registry login, and multi-platform PR builds without publishing.
- Docker Compose usage and upgrade instructions, plus a standalone `compose.watchtower.yml`.
- Tests for image tag policy, including prerelease and stable release behavior.

### Changed

- Development version updated to v1.7.4.
- The Dockerfile tests on the native builder and cross-compiles for the target platform.
- README documents Docker Hub images alongside local build instructions.

## [1.7.3]

### Added

- Complete instructions for cloning the fork, building a local image, and updating it.
- This changelog and release notes extraction with version validation.
- Draft GitHub prereleases with binaries and notes taken from the changelog.
- Local Docker image build validation in CI.

### Changed

- README focused on the Geek-MD fork, its origin, development status, and personal use.
- Development version updated to v1.7.3.
- Release archives include the README, changelog, license, and VERSION file.
- Documentation publishing requires manual execution.

### Fixed

- CI failure caused by empty registry credentials when attempting to publish images.
- Inherited release configuration targeting containrrr's registries.

### Removed

- Automatic Docker Hub and GHCR image publishing from development and release workflows.
- External registry secrets required to build the project or prepare a release.

## [1.7.2] - Initial fork baseline

### Added

- Automatic Docker API negotiation while preserving explicit version overrides.
- Negotiation tests for older daemons, Docker 29, and later API versions.
- Docker 24, 28, and 29 integration matrix to verify container replacement.
- VERSION file for local builds.

### Changed

- Docker SDK and CLI upgraded from 24.0.7 to 28.5.2.
- Minimum Go version raised to 1.24 and workflows updated accordingly.
- Types and API calls adapted to the new SDK and image configuration format.
- The self-contained Dockerfile builds the fork's checkout instead of cloning upstream.

### Fixed

- Hardcoded API version 1.25 preventing connections to Docker 29.
- Per-network MAC addresses being sent to daemons with API versions older than 1.44.
- Loss of the previous image reference in the Docker 29 update integration test.

### Removed

- `pull_request_target` triggers restricted in public repositories.
- Inherited automatic Dependabot approvals and pull request greetings.
