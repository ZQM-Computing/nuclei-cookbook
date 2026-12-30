# Installation and runtime prerequisites

## Offline pattern

The bundled Nuclei JSON finding is flattened using Python's standard library. It does not require Nuclei, templates, a target, network access, or scanner execution:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional Nuclei scanner

The README identifies Nuclei in the historical fleet tooling but does not pin a release. For authorized security testing, install an exact release binary from the official [ProjectDiscovery Nuclei releases](https://github.com/projectdiscovery/nuclei/releases), verify its checksum/signature where provided, and record OS/architecture and version. Keep templates versioned and record their provenance; template updates are executable code and must be reviewed before use.

Verify the binary version without scanning a target. Do not run `-update-templates` or scan commands as part of installation verification. Any active scan requires explicit authorization for the exact target and scope, a rate/concurrency budget, and a maintenance window. Never point examples at third-party or fleet targets by default.

**Status: offline fixture runnable; Nuclei binary/template installation and scanner behavior remain unverified.**
