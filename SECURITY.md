# Security

This is a static documentation generator and not a production NGINX server.
The Python build executes repository-controlled code. Review all source,
configuration, themes and dependencies before building; do not accept arbitrary
untrusted Markdown or reStructuredText as a safe input format.

## Controls

- Local preview binds to 127.0.0.1, refuses root execution and sends basic
  browser security headers. It is not a production deployment configuration.
- GitHub Actions use read-only repository permissions and do not persist
  checkout credentials. The Security workflow uses pip-audit on the installed
  documentation environment and Bandit on Python sources (medium or higher
  severity and confidence); failures are not suppressed.
- Gitleaks scans available Git history and current files with redacted logs.
  CI verifies the SHA-256 of the official Linux x64 release before execution.
- Semgrep runs registry security-audit rules in local CLI mode with metrics
  disabled. Its rules can change; findings fail the job. Template anchor URLs
  use explicit relative or HTTPS prefixes; dynamic attributes are quoted.
  Sitemap XML is written with escaped text, not parsed.
- CodeQL scans Python and JavaScript/TypeScript and uploads findings to GitHub
  code scanning. A successful analysis run does not mean there are no alerts.
  The CodeQL job alone receives security-events write permission.
- Docker uses a non-root multi-stage build and an unprivileged NGINX runtime;
  Compose drops all capabilities, uses a read-only root filesystem, limits
  resources, and publishes only to host loopback. CI checks the live preview.
  Do not expose this preview publicly.
- Dependabot proposes dependency and Actions updates once the configuration
  is on the default branch. The scheduled security workflow also runs from
  the default branch after integration.

## Limits

Direct requirements are pinned, but transitive packages are not hash-locked.
Docker base images use mutable tags; their OS packages are not yet vulnerability
scanned. Docker isolation is not a virtual machine or a guarantee against
container escape. Scanners cannot establish absence of malware, secret leaks,
JavaScript vulnerabilities, unsafe legacy examples, or browser XSS. No public deployment,
penetration test, or certification is implied. Require the documentation and
security checks in branch protection before merging. Do not publish private
information in this public repository. Report suspected security issues
privately to the repository owner, not in a public issue.
