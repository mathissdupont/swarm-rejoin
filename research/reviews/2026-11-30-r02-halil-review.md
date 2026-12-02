# R02 cross-review - Halil Abacı - 2026-11-30

## Scope and disposition

This review covers the [secure update foundations report](../reports/R02_Secure_Update_Foundations.md), its mechanism/threat table and both worked traces, and the [Python-TUF assessment](../reports/R02_Verification_Library_Assessment.md). These are Samet Ünsal's author-stage artifacts from [PR #18](https://github.com/mathissdupont/swarm-rejoin/pull/18) for [R02 / issue #2](https://github.com/mathissdupont/swarm-rejoin/issues/2).

**Disposition: support with citation clarifications.** Halil explicitly supported the two principles below and the handling of both failure traces in his review conversation. The source checks and documentation edits in this record were prepared with assistant support. The review exercised the logic of the written scenarios. No prototype, field trial, or conformance test was run.

## Reviewer positions and resolutions

| Point | Position expressed by Halil | Resolution in the report |
| --- | --- | --- |
| Mandatory security under mission pressure | A failed mandatory condition excludes the action even when allowing it would improve mission utility. | Reference [I7](../../docs/05-threat-model.md) and [ADR 0002 U3](../../docs/decisions/0002-update-mvp-requirements.md) directly. A service shortfall is a project outcome when the remaining actions cannot meet demand. |
| Old evidence after restart | A signed response to a current challenge can carry an older observation. Assess the evidence relevant to the current software and navigation state before granting a dependent role. | Cite RFC 9334 section 7.4 for appraisal trust inputs, sections 10.2 and 10.4 for the timing distinction, and section 12.2 for message protection. Attribute boot/session and sample-age rules to the [D01 contract](../../docs/14-recovery-and-role-contract.md). |
| Trace A: interrupted download | Keep the authorized and healthy active application, withhold activation of the partial candidate, and check role eligibility separately. | Supported under ADR 0002 U3/U4. The complete candidate and current metadata must pass their checks before activation. |
| Trace B: unreliable GNSS time | Reject expired metadata when sufficient independent time evidence establishes expiration. Defer the new update when freshness cannot be established and assess any continued service separately. | Supported under ADR 0002 U6. The two outcomes differ because the evidence available to the device differs. |

No substantive disagreement emerged on these four points. The report edits resolve attribution with more precise source links. The accepted behavior is recorded in ADR 0002.

## Mechanism/threat table check

| Threat or failure in the report | Checked evidence and interpretation |
| --- | --- |
| Unauthorized update | RFC 9019 sections 2-3 separate provisioning, delivery, consumption and verification. TUF sections 2.1 and 4.3 define trust roles. ADR 0002 U2/U3 supplies the project's provisioned update authority. Device authentication alone does not authorize a release. |
| Changed or incomplete payload | RFC 9124 sections 3.13-3.15 and TUF sections 4.5 and 5.7 support checking complete target bytes against authenticated size and digest information. ADR 0002 U3/U4 applies this before activation. |
| Wrong device or incompatible component | RFC 9124 sections 3.3-3.6, 3.11 and 4.3.2 support target and applicability checks. Uptane Standard section 5.3.2 addresses dependencies and conflicts. Exact project protocol and mission-role compatibility are separate from matching identifiers. |
| Replay or metadata regression | RFC 9124 sections 3.2 and 4.3.1 and TUF sections 5.4-5.6 support metadata state and version checks. The application release label does not carry this ordering policy. |
| Faulty clock or freeze during isolation | Uptane Deployment Best Practices sections 3.1-3.1.1 supports the clock-risk interpretation. TUF expiration checks depend on the reference time. ADR 0002 U6 sets the conservative update response. Cached state cannot prove that no newer release exists during isolation. |
| Interrupted transfer or failed installation | RFC 9019 section 4 describes recovery options. Uptane Standard sections 5.4.3.3-5.4.3.6 distinguish downloading, verifying, installing and reporting. ADR 0002 U3/U4 governs the project's staging and current-role rules. |
| Recovery reintroduces prohibited bytes | RFC 9124 section 4.3.1 distinguishes a manifest sequence from the version of the image it names. Uptane Standard section 5.4.3.4 checks an image release counter. The persistent security floor and fallback policy come from the project design and ADR 0002 U5. |
| Old evidence after restart | RFC 9334 sections 10.2 and 10.4 distinguish response signing time from claim value generation time. Sections 7.4 and 12.2 provide trust and message-protection context. D01 defines the boot/session, provenance, original sample age and role checks needed by this project. |
| Mission pressure overrides security | Project I7 and ADR 0002 U3 require all mandatory gates. Mission utility can rank admissible actions. When none can meet demand, the modeled consequence is a service shortfall. |

## Worked-trace check

### A. Interruption during download

At section 7 steps 3-4, incomplete staged bytes have no successful full verification result. The still-authorized, healthy active application can keep running while the candidate is staged, with any mission permission conditional on current software and navigation evidence. At steps 5-6, resuming or restarting transfer does not carry forward a completed verification or role grant. Before activation, check the complete candidate and applicable current metadata. After activation, check health and appraise current evidence for the role again.

RFC 9019 section 4 and Uptane Standard sections 5.4.3.3-5.4.3.6 support separating recovery, verification, installation, and reporting. ADR 0002 U3/U4 determines the outcome of this trace. The write/commit boundaries and the behavior under crashes or power loss require D02 design and tests.

### B. Valid signature with unreliable GNSS time

At section 8 steps 1-2, the valid signature supplies evidence about the signer and metadata integrity. Nominal position residuals do not establish clock trust. At steps 3-4, reject if a sufficiently trustworthy independent time bound proves expiration. If available evidence cannot establish freshness, record it as unknown and defer acceptance under U6. At step 5, a previously authorized active application is evaluated using the requirements of the proposed service. Evaluator knowledge of actual expiration is ground truth for the designed trace. The device decision uses only its own available evidence.

Uptane Deployment Best Practices sections 3.1-3.1.1 explain why the direction of time error matters. TUF sections 5.4-5.6 define expiry checks against a fixed update-start reference. ADR 0002 U6 determines how this project handles missing evidence. Offline service loss and controlled clock integration remain open.

## Fallback and verification-library assessment

- **Fallback versus downgrade (sections 4 and 10).** The release label identifies an application release, the authenticated metadata sequence orders statements from the authority, and the persistent security floor constrains which image may run. RFC 9124 section 4.3.1 explicitly allows a newer authorized manifest to designate an older image. Under U5, the retained image must still be authorized, verified, compatible and within the current restrictions. The hypothetical epoch-2 fallback in section 10 meets a floor of 2 and fails a floor of 3. A past signature cannot supply current authorization, and recovering the image or application data must preserve security state.
- **Python-TUF 7.0.1.** The versioned Updater API supports explicit trusted-root bootstrap, metadata refresh, target lookup and verified download. The pinned implementation's TargetFile verifies length and hashes and leaves custom field semantics to the application. The inspected public Updater constructor has no reference-clock argument. This supports using Python-TUF as the first verification reference to evaluate. Project target and compatibility policy, trusted time integration, protected persistent state, install/recovery and post-activation evidence require project decisions and validation.

## Source access and limits

Accessed 2026-11-30. Reading depth was limited to the sections and declarations cited here. The archive records contain the prior acquisition dates, version provenance and checksum details.

| Source | Sections or declarations checked | Access |
| --- | --- | --- |
| A Firmware Update Architecture for Internet of Things | RFC 9019 sections 2-4 | [Archive](../library/rfc9019/README.md), [IETF](https://datatracker.ietf.org/doc/html/rfc9019) |
| A Manifest Information Model for Firmware Updates in Internet of Things (IoT) Devices | RFC 9124 sections 3.2-3.6, 3.11, 3.13-3.15 and 4.3.1-4.3.2 | [Archive](../library/rfc9124/README.md), [IETF](https://datatracker.ietf.org/doc/html/rfc9124) |
| The Update Framework Specification | Sections 2.1, 4.3, 4.5 and 5.4-5.7, pinned revision e2bc7d8 | [Archive](../library/tuf-spec/README.md), [upstream revision](https://github.com/theupdateframework/specification/blob/e2bc7d83d0740aaae8dd7133dd4f237ce3d86b16/tuf-spec.md) |
| Uptane Standard for Design and Implementation 2.1.0 | Sections 5.3.2 and 5.4.3.3-5.4.3.6 | [Archive](../library/uptane-standard/README.md), [Uptane](https://uptane.org/docs/2.1.0/standard/uptane-standard) |
| Uptane Deployment Best Practices v.2.1.0 | Sections 3.1-3.1.1 | [Archive](../library/uptane-deployment/README.md), [Uptane](https://uptane.org/docs/2.1.0/deployment/best-practices) |
| Remote ATtestation procedureS (RATS) Architecture | RFC 9334 section 7.4, sections 10.2 and 10.4, and section 12.2 | [Archive](../library/rfc9334/README.md), [RFC Editor](https://www.rfc-editor.org/rfc/rfc9334.html) |
| Python-TUF 7.0.1 | Updater constructor, refresh/lookup/download, and pinned TargetFile length/hash and custom field behaviors | [Source record](../library/python-tuf/README.md), [versioned Updater API](https://theupdateframework.readthedocs.io/en/v7.0.1/api/tuf.ngclient.updater.html), [pinned implementation](https://github.com/theupdateframework/python-tuf/blob/49eb1da48c58cf0cbb0f2e490f7ad39fbd8c1f15/tuf/api/_payload.py) |
| Project threat model, ADR 0002, and D01 contract | I7, decisions U2-U6, navigation context and evidence invalidation rules | [Threat model](../../docs/05-threat-model.md), [ADR 0002](../../docs/decisions/0002-update-mvp-requirements.md), [D01 contract](../../docs/14-recovery-and-role-contract.md) |

This submission records the cross-review requested by issue #2 for maintainer consideration. Timing and retention budgets, crash-safe persistence, target-hardware fit and integration behavior remain unverified.\n