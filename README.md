# Composite Subscriptions

Local OpenAPI 3.0.3 experiment for [Commonalities #556](https://github.com/camaraproject/Commonalities/issues/556). [Source](code/API_definitions/composite-subscriptions.yaml) and [single-file bundle](dist/composite-subscriptions.yaml). See [findings and open validation issue](FINDINGS.md).

This repository follows the CAMARA API repository layout. It is a personal public draft at [rartych/CompositeSubscriptions](https://github.com/rartych/CompositeSubscriptions), with no release publication, production contacts, or server implementation.

Repository conventions:

- `code/API_definitions/` contains the OpenAPI entry point.
- `code/common/` contains the pinned shared Commonalities artifacts used by the PoC.
- `code/domains/` contains byte-identical portable domain components copied from their owning API repositories.
- `code/Test_definitions/` contains the repository test-definition notice; cross-domain PoC tests remain under `tests/`.
- `documentation/` contains repository supporting documentation.
- `dist/` contains the generated single-file bundle and is not a source of truth.
- `.github/workflows/` contains the standard CAMARA validation and release caller workflows.

The sample subscription template provides the four lifecycle operations and sink callback. A subscription selects exactly one of five business types. Each branch validates `types` together with `config`; responses use their own constraints. A paginated list can contain subscriptions from both domains. The callback uses eleven individually tagged variants, including six non-subscribable lifecycle events.

The two `code/domains/` fragments are unmodified copies from DeviceLocation and DeviceReachabilityStatus. They require only adjacent `code/common/` libraries (0.9.0). Never edit a copy; replace it from its owner and verify SHA-256. The roots own operation-level scope alternatives. Adding a domain requires explicit branch references, grants, error review and fixtures, not merging paths.

From this directory with Redocly CLI 2.72.1 on PATH:

```powershell
redocly.cmd bundle code/API_definitions/composite-subscriptions.yaml --component-renaming-conflicts-severity=error -o dist/composite-subscriptions.yaml
python tests/correlation.py
```

The correlation test needs PyYAML. The parent workspace supplies cross-repository contract and instance checks. One manager assigns opaque IDs across domains; the operation-level scope alternatives alone do not authorize individual event types or resources.

The release plan intentionally keeps this API in `draft`/`wip` status. Ownership and release metadata must be agreed before this PoC can become a CAMARA project repository.

The local CAMARA validation run has no errors. It reports a hint because the event enums are external domain references, and Gherkin style warnings because the draft repository scenario is intentionally minimal. The complete cross-domain fixture matrix remains in the parent workspace `tests/` directory.
