# CI/CD and Deployment Strategy

## GitHub Actions Pipeline

The project uses GitHub Actions for automated testing.

Workflow:
1. Code is pushed to GitHub.
2. Pipeline starts automatically.
3. Dependencies are installed.
4. Tests are executed.

## Handling Secrets

Sensitive information like API keys should be stored in:

GitHub Repository Secrets

Never store API keys directly in code.

## Rollback Plan

If deployment fails:
- Identify the faulty commit.
- Revert to the previous stable version.
- Deploy the stable build again.