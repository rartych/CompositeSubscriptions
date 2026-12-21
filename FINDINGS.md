# Open issue: event classification does not guarantee payload validation

Status: local follow-up to [#556](https://github.com/camaraproject/Commonalities/issues/556), not filed upstream. The Geofencing callback now separates business and lifecycle groups like Reachability. The disjoint type enums select the correct group, but a discriminator mapping is not a portable assertion that the mapped child validates. Children inherit from parents, not the reverse.

## Reproducer

```json
{"id":"e1","source":"https://example.org","specversion":"1.0","time":"2026-12-18T10:00:00Z","type":"org.camaraproject.geofencing-subscriptions.v0.area-left","data":{"subscriptionId":"g1"}}
```

```json
{"id":"e2","source":"https://example.org","specversion":"1.0","time":"2026-12-18T10:00:00Z","type":"org.camaraproject.device-reachability-status-subscriptions.v0.reachability-data","data":{}}
```

Measured on equivalent fixtures before and after Redocly 2.72.1 bundling. The workspace verifier resolves schema references and removes discriminator annotations for the structural pass, then separately looks up the mapped child. It runs Draft4Validator and openapi-schema-validator 0.9.0 OAS30Validator. This is not a claim about automatic dispatch in every tool.

| Case | Standalone root without dispatch | Mapped child | Composite |
|---|---|---|---|
| Geofencing missing area in supplied data | Accept | Reject | Reject |
| Reachability empty data object | Accept | Reject | Reject |
| Either event without data | Accept | Accept | Accept |
| Valid concrete payload | Accept | Accept | Accept |

Each composite variant intersects an existing child with a singleton `type` enum. This avoids multiple matches even when different event names share a payload. All eleven keys resolve to their intended child. The standalone roots intentionally retain optional data and earlier payload acceptance. The template's concrete examples require data; the sources do not.

## Further simplification: constrain the payload at group level

Future option only. Reachability has three business IDs but one payload. Its business group could constrain `data` alongside `type` in the existing object branch of `allOf`, retaining its discriminator:

```yaml
properties:
  type:
    $ref: '#/components/schemas/ReachabilityApiEventType'
  data:
    $ref: '#/components/schemas/ReachabilityDataSmsDisconnected'
```

This would reject `{}` as supplied data without requiring data to be present. It would also tighten the standalone root, so it is not part of the extraction. Geofencing's AreaEntered and AreaLeft have equivalent constraints today but independent names. Only share a payload if their maintainers agree to evolve them together. A oneOf of identical shapes fails for valid instances. Lifecycle reasons and Geofencing's mandatory area and extra termination reason must stay distinct. Before adoption, compare invalid, absent and valid data for every ID; check generated clients and mapping targets, agree on compatibility and split groups when payloads diverge.

## Component migration

`GeofencingEventType` was removed without an alias. This breaks direct references and may remove a generated SDK enum. `SubscriptionEventType` remains the standalone business string alias. Use `GeofencingSubscriptionLifecycleEventType` for lifecycle strings or a consumer-side union of both string enums. `GeofencingNotificationEvent` still names a callback object, now a union. Business children no longer accept lifecycle types and vice versa. No event ID changed. SDK generation was not verified.

## Repository structure

The composite repository uses the standard CAMARA layout, including repository metadata, issue templates, validation workflow, `release-plan.yaml`, `code/API_definitions`, `code/Test_definitions`, `code/common`, `documentation`, `CHANGELOG`, and governance files. It is published as a personal PoC at `rartych/CompositeSubscriptions`; it has no release publication or production server. Release automation is intentionally disabled. The release plan is schema-valid draft metadata; contacts and release participation require project approval.
