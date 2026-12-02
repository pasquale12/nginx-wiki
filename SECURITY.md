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
- Dependabot proposes dependency and Actions updates once the configuration
  is on the default branch. The scheduled security workflow also runs from
  the default branch after integration.

## Limits

Direct requirements are pinned, but transitive packages are not hash-locked.
Python scanners cannot establish absence of malware, secret leaks, JavaScript
vulnerabilities, unsafe legacy examples, or browser XSS. No public deployment,
penetration test, or certification is implied. Require the documentation and
security checks in branch protection before merging. Do not publish private
information in this public repository. Report suspected security issues
privately to the repository owner, not in a public issue.
