# The 320 assessment objectives, each classified and given its evidence artifact

The words of the objectives are those of NIST: Ross R, Dempsey K, Pillitteri V (2018), *Assessing Security Requirements
for Controlled Unclassified Information*, NIST Special Publication 800-171A, National Institute of Standards and
Technology, <https://doi.org/10.6028/NIST.SP.800-171A>. Republished courtesy of the National Institute of Standards and
Technology. They were compared with that document on 2026-12-27. Without "Determine if", each is quoted whole. The
classes, the evidence, and what is marked "Our remark" are ours, and NIST has not reviewed them.

MECH means that a system could do it, and not that this one does. `cmmc.md` says in part 7 what is met.

## Method: how an objective's class was derived

800-171A splits nearly every requirement into definition objectives ("X is defined / identified / specified") and
implementation objectives ("X is enforced / implemented / controlled"). The verb decides the KIND column: DEF for the
definition half (105 objectives), IMPL for the rest (215).

Classes carry the same semantics as the requirement-level reading: MECH (an OS mechanism implements or enforces it, and
the evidence is generated), ASSIST (the OS materially eases or evidences it; the content or the action is the
organization's), ORG (people, paper, or premises; the OS at most records).

The audited cells, and the discriminator each audit produced:

- **MECH-requirement DEF objectives (81, all read).** These split on whether the defined subject is a PARAMETER or a
  POPULATION. A parameter - a lockout threshold, a session-lock period, an audit-record content spec, the
  essential-ports set, a password rule - is carried and enforced by the same configuration field, so the definition
  artifact is generated and the objective stays MECH (45 of the 81). A population - authorized users, privileged
  accounts, mobile devices, external connections, system boundaries, duties requiring separation - exists outside the
  system; the declarative configuration is where the organization's decision is RECORDED, provably, but the content is
  theirs, so the objective is ASSIST (36 of the 81). This is the single largest correction to the requirement-level view
  and it does not change scoring, which attaches to requirements: it locates which objectives inside a MECH requirement
  need organizational input, which is exactly what an SSP generator must prompt for.
- **ORG-requirement IMPL objectives (44, all read).** Seven move to ASSIST because a named OS mechanism materially eases
  them: media sanitization (3.8.3[a][b] - the sanitize tooling ships with the OS), cryptographic protection of media in
  transport (3.8.6 - full-disk encryption is an OS capability), removable-media control (3.8.7, 3.8.8 - a device-policy
  rule in the udev/mdevd layer can enforce both, and these two are MECH-capable if that rule is ever built), access
  termination on personnel action (3.9.2[b] - one configuration change with a provable closure), and periodic control
  assessment (3.12.1[b] - phase2-verify is an automated control assessment running at every boot). The other 37 stay
  ORG: physical protection, escorts, screening, paper media.
- **ASSIST-requirement DEF objectives (13, all read) plus the scan objectives.** Three move to MECH: 3.11.2[d][e] and
  3.11.3[a], because the closure manifest names every package at exact version, so a CVE scanner over it mechanizes
  vulnerability identification. The mechanism is named and unbuilt; the class follows the reading's convention that MECH
  states capability, not current state.
- **Everything else (182 objectives) inherits its requirement's class unaudited.** MECH-requirement IMPL objectives
  (132) and ASSIST-requirement IMPL objectives (39) and ORG DEF objectives (11) were spot-checked, not read row by row.
  A later pass that reads one and disagrees corrects the row and dates it.

## The result

| class | objectives | share |
|---|---|---|
| MECH | 173 | 54% |
| ASSIST | 96 | 30% |
| ORG | 51 | 16% |
| total | 320 | |

Moves against the requirement-level inheritance: 36 MECH to ASSIST (the population definitions), 7 ORG to ASSIST (the
named mechanisms above), 3 ASSIST to MECH (the closure scan). Net: the objective-level view is less mechanized than the
requirement-level headline (54% of objectives against 64% of point mass) and the difference is precisely the
organizational content an SSP generator must collect. That is the second finding in favor of the generator being first
among equals: its prompt list is the 96 ASSIST objectives (36 of them the population definitions living inside MECH
requirements), and this table is that list.

Six rows broke the derivation above and were corrected on 2026-12-31, by reading each against its class: 3.1.4[b] and
3.13.5[a] take E-SSP like every other ASSIST row, the three 3.4.5 rows take E-ORG like every other ORG row, and
3.13.5[b] is MECH, since it says what the system's separation does. That moves one objective from ASSIST to MECH, so the
table reads 173 and 96. The 2026-08-22 paragraph below is the record of that day and stands as written.

## Evidence artifact vocabulary

| code | artifact | exists today |
|---|---|---|
| E-CFG | the declarative configuration and closure manifest; definition and enforcement provable from source | yes |
| E-VER | boot-time verifier output (phase2-verify, saxum-status) | yes |
| E-LOG | supervised per-service log streams under /var/log | yes; protected destination queued |
| E-PKG | derivation and package metadata at exact versions, for flaw and vulnerability objectives | manifest yes; CVE scanner named, unbuilt |
| E-SSP | generated SSP section carrying org-supplied content beside system facts | queued, first among equals |
| E-ORG | organizational record outside the system | not ours |

Assignment below is by rule (MECH DEF gets E-CFG; MECH IMPL gets E-CFG+E-VER, or E-LOG in the audit family, or E-PKG in
risk assessment; ASSIST gets E-SSP; ORG gets E-ORG), so the column is derivable and any row can be re-checked against
the rule.

## The table

### 3.1 Access Control

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.1.1[a] | DEF | ASSIST | E-SSP | authorized users are identified. |
| 3.1.1[b] | DEF | ASSIST | E-SSP | processes acting on behalf of authorized users are identified. |
| 3.1.1[c] | DEF | ASSIST | E-SSP | devices (and other systems) authorized to connect to the system are identified. |
| 3.1.1[d] | IMPL | MECH | E-CFG+E-VER | system access is limited to authorized users. |
| 3.1.1[e] | IMPL | MECH | E-CFG+E-VER | system access is limited to processes acting on behalf of authorized users. |
| 3.1.1[f] | IMPL | MECH | E-CFG+E-VER | system access is limited to authorized devices (including other systems). |
| 3.1.2[a] | DEF | ASSIST | E-SSP | the types of transactions and functions that authorized users are permitted to execute are defined. |
| 3.1.2[b] | IMPL | MECH | E-CFG+E-VER | system access is limited to the defined types of transactions and functions for authorized users. |
| 3.1.3[a] | DEF | ASSIST | E-SSP | information flow control policies are defined. |
| 3.1.3[b] | DEF | MECH | E-CFG | methods and enforcement mechanisms for controlling the flow of CUI are defined. |
| 3.1.3[c] | DEF | ASSIST | E-SSP | designated sources and destinations (e.g., networks, individuals, and devices) for CUI within the system and between interconnected systems are identified. |
| 3.1.3[d] | DEF | ASSIST | E-SSP | authorizations for controlling the flow of CUI are defined. |
| 3.1.3[e] | IMPL | MECH | E-CFG+E-VER | approved authorizations for controlling the flow of CUI are enforced. |
| 3.1.4[a] | DEF | ASSIST | E-SSP | the duties of individuals requiring separation are defined. |
| 3.1.4[b] | IMPL | ASSIST | E-SSP | responsibilities for duties that require separation are assigned to separate individuals. |
| 3.1.4[c] | IMPL | MECH | E-CFG+E-VER | access privileges that enable individuals to exercise the duties that require separation are granted to separate individuals. |
| 3.1.5[a] | DEF | ASSIST | E-SSP | privileged accounts are identified. |
| 3.1.5[b] | IMPL | MECH | E-CFG+E-VER | access to privileged accounts is authorized in accordance with the principle of least privilege. |
| 3.1.5[c] | DEF | MECH | E-CFG | security functions are identified. |
| 3.1.5[d] | IMPL | MECH | E-CFG+E-VER | access to security functions is authorized in accordance with the principle of least privilege. |
| 3.1.6[a] | DEF | MECH | E-CFG | nonsecurity functions are identified. |
| 3.1.6[b] | IMPL | MECH | E-CFG+E-VER | users are required to use non-privileged accounts or roles when accessing nonsecurity functions. |
| 3.1.7[a] | DEF | MECH | E-CFG | privileged functions are defined. |
| 3.1.7[b] | DEF | ASSIST | E-SSP | non-privileged users are defined. |
| 3.1.7[c] | IMPL | MECH | E-CFG+E-VER | non-privileged users are prevented from executing privileged functions. |
| 3.1.7[d] | IMPL | MECH | E-CFG+E-VER | the execution of privileged functions is captured in audit logs. |
| 3.1.8[a] | DEF | MECH | E-CFG | the means of limiting unsuccessful logon attempts is defined. |
| 3.1.8[b] | IMPL | MECH | E-CFG+E-VER | the defined means of limiting unsuccessful logon attempts is implemented. |
| 3.1.9[a] | IMPL | MECH | E-CFG+E-VER | privacy and security notices required by CUI-specified rules are identified, consistent, and associated with the specific CUI category. |
| 3.1.9[b] | IMPL | MECH | E-CFG+E-VER | privacy and security notices are displayed. |
| 3.1.10[a] | DEF | MECH | E-CFG | the period of inactivity after which the system initiates a session lock is defined. |
| 3.1.10[b] | IMPL | MECH | E-CFG+E-VER | access to the system and viewing of data is prevented by initiating a session lock after the defined period of inactivity. |
| 3.1.10[c] | IMPL | MECH | E-CFG+E-VER | previously visible information is concealed via a pattern-hiding display after the defined period of inactivity. |
| 3.1.11[a] | DEF | MECH | E-CFG | conditions requiring a user session to terminate are defined. |
| 3.1.11[b] | IMPL | MECH | E-CFG+E-VER | a user session is automatically terminated after any of the defined conditions occur. |
| 3.1.12[a] | DEF | ASSIST | E-SSP | remote access sessions are permitted. |
| 3.1.12[b] | DEF | MECH | E-CFG | the types of permitted remote access are identified. |
| 3.1.12[c] | IMPL | MECH | E-CFG+E-VER | remote access sessions are controlled. |
| 3.1.12[d] | IMPL | MECH | E-CFG+E-VER | remote access sessions are monitored. |
| 3.1.13[a] | DEF | MECH | E-CFG | cryptographic mechanisms to protect the confidentiality of remote access sessions are identified. |
| 3.1.13[b] | IMPL | MECH | E-CFG+E-VER | cryptographic mechanisms to protect the confidentiality of remote access sessions are implemented. |
| 3.1.14[a] | IMPL | MECH | E-CFG+E-VER | managed access control points are identified and implemented. |
| 3.1.14[b] | IMPL | MECH | E-CFG+E-VER | remote access is routed through managed network access control points. |
| 3.1.15[a] | DEF | ASSIST | E-SSP | privileged commands authorized for remote execution are identified. |
| 3.1.15[b] | DEF | ASSIST | E-SSP | security-relevant information authorized to be accessed remotely is identified. |
| 3.1.15[c] | IMPL | MECH | E-CFG+E-VER | the execution of the identified privileged commands via remote access is authorized. |
| 3.1.15[d] | IMPL | MECH | E-CFG+E-VER | access to the identified security-relevant information via remote access is authorized. |
| 3.1.16[a] | DEF | ASSIST | E-SSP | wireless access points are identified. |
| 3.1.16[b] | IMPL | MECH | E-CFG+E-VER | wireless access is authorized prior to allowing such connections. |
| 3.1.17[a] | IMPL | MECH | E-CFG+E-VER | wireless access to the system is protected using authentication. |
| 3.1.17[b] | IMPL | MECH | E-CFG+E-VER | wireless access to the system is protected using encryption. |
| 3.1.18[a] | DEF | ASSIST | E-SSP | mobile devices that process, store, or transmit CUI are identified. |
| 3.1.18[b] | IMPL | MECH | E-CFG+E-VER | mobile device connections are authorized. |
| 3.1.18[c] | IMPL | MECH | E-CFG+E-VER | mobile device connections are monitored and logged. |
| 3.1.19[a] | DEF | ASSIST | E-SSP | mobile devices and mobile computing platforms that process, store, or transmit CUI are identified. |
| 3.1.19[b] | IMPL | MECH | E-CFG+E-VER | encryption is employed to protect CUI on identified mobile devices and mobile computing platforms. |
| 3.1.20[a] | DEF | ASSIST | E-SSP | connections to external systems are identified. |
| 3.1.20[b] | DEF | ASSIST | E-SSP | the use of external systems is identified. |
| 3.1.20[c] | IMPL | MECH | E-CFG+E-VER | connections to external systems are verified. |
| 3.1.20[d] | IMPL | MECH | E-CFG+E-VER | the use of external systems is verified. |
| 3.1.20[e] | IMPL | MECH | E-CFG+E-VER | connections to external systems are controlled/limited. |
| 3.1.20[f] | IMPL | MECH | E-CFG+E-VER | the use of external systems is controlled/limited. |
| 3.1.21[a] | IMPL | MECH | E-CFG+E-VER | the use of portable storage devices containing CUI on external systems is identified and documented. |
| 3.1.21[b] | DEF | ASSIST | E-SSP | limits on the use of portable storage devices containing CUI on external systems are defined. |
| 3.1.21[c] | IMPL | MECH | E-CFG+E-VER | the use of portable storage devices containing CUI on external systems is limited as defined. |
| 3.1.22[a] | DEF | ORG | E-ORG | individuals authorized to post or process information on publicly accessible systems are identified. |
| 3.1.22[b] | DEF | ORG | E-ORG | procedures to ensure CUI is not posted or processed on publicly accessible systems are identified. |
| 3.1.22[c] | IMPL | ORG | E-ORG | a review process is in place prior to posting of any content to publicly accessible systems. |
| 3.1.22[d] | IMPL | ORG | E-ORG | content on publicly accessible systems is reviewed to ensure that it does not include CUI. |
| 3.1.22[e] | IMPL | ORG | E-ORG | mechanisms are in place to remove and address improper posting of CUI. |

### 3.2 Awareness and Training

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.2.1[a] | DEF | ORG | E-ORG | security risks associated with organizational activities involving CUI are identified. |
| 3.2.1[b] | DEF | ORG | E-ORG | policies, standards, and procedures related to the security of the system are identified. |
| 3.2.1[c] | IMPL | ORG | E-ORG | managers, systems administrators, and users of the system are made aware of the security risks associated with their activities. |
| 3.2.1[d] | IMPL | ORG | E-ORG | managers, systems administrators, and users of the system are made aware of the applicable policies, standards, and procedures related to the security of the system. |
| 3.2.2[a] | DEF | ORG | E-ORG | information security-related duties, roles, and responsibilities are defined. |
| 3.2.2[b] | IMPL | ORG | E-ORG | information security-related duties, roles, and responsibilities are assigned to designated personnel. |
| 3.2.2[c] | IMPL | ORG | E-ORG | personnel are adequately trained to carry out their assigned information security-related duties, roles, and responsibilities. |
| 3.2.3[a] | DEF | ORG | E-ORG | potential indicators associated with insider threats are identified. |
| 3.2.3[b] | IMPL | ORG | E-ORG | security awareness training on recognizing and reporting potential indicators of insider threat is provided to managers and employees. |

### 3.3 Audit and Accountability

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.3.1[a] | DEF | MECH | E-CFG | audit logs needed (i.e., event types to be logged) to enable the monitoring, analysis, investigation, and reporting of unlawful or unauthorized system activity are specified. |
| 3.3.1[b] | DEF | MECH | E-CFG | the content of audit records needed to support monitoring, analysis, investigation, and reporting of unlawful or unauthorized system activity is defined. |
| 3.3.1[c] | IMPL | MECH | E-LOG | audit records are created (generated). |
| 3.3.1[d] | IMPL | MECH | E-LOG | audit records, once created, contain the defined content. |
| 3.3.1[e] | DEF | MECH | E-CFG | retention requirements for audit records are defined. |
| 3.3.1[f] | IMPL | MECH | E-LOG | audit records are retained as defined. |
| 3.3.2[a] | DEF | MECH | E-CFG | the content of the audit records needed to support the ability to uniquely trace users to their actions is defined. |
| 3.3.2[b] | IMPL | MECH | E-LOG | audit records, once created, contain the defined content. |
| 3.3.3[a] | DEF | ASSIST | E-SSP | a process for determining when to review logged events is defined. |
| 3.3.3[b] | IMPL | ASSIST | E-SSP | event types being logged are reviewed in accordance with the defined review process. |
| 3.3.3[c] | IMPL | ASSIST | E-SSP | event types being logged are updated based on the review. |
| 3.3.4[a] | DEF | ASSIST | E-SSP | personnel or roles to be alerted in the event of an audit logging process failure are identified. |
| 3.3.4[b] | DEF | MECH | E-CFG | types of audit logging process failures for which alert will be generated are defined. |
| 3.3.4[c] | IMPL | MECH | E-CFG+E-LOG | identified personnel or roles are alerted in the event of an audit logging process failure. **Our remark:** named on 2026-08-22 and not built: a fault of the audit log that the control center and the command line show (§11, §26.1). |
| 3.3.5[a] | DEF | ASSIST | E-SSP | audit record review, analysis, and reporting processes for investigation and response to indications of unlawful, unauthorized, suspicious, or unusual activity are defined. |
| 3.3.5[b] | IMPL | MECH | E-LOG | defined audit record review, analysis, and reporting processes are correlated. |
| 3.3.6[a] | IMPL | MECH | E-LOG | an audit record reduction capability that supports on-demand analysis is provided. |
| 3.3.6[b] | IMPL | MECH | E-LOG | a report generation capability that supports on-demand reporting is provided. |
| 3.3.7[a] | IMPL | MECH | E-LOG | internal system clocks are used to generate time stamps for audit records. |
| 3.3.7[b] | DEF | MECH | E-CFG | an authoritative source with which to compare and synchronize internal system clocks is specified. |
| 3.3.7[c] | IMPL | MECH | E-LOG | internal system clocks used to generate time stamps for audit records are compared to and synchronized with the specified authoritative time source. |
| 3.3.8[a] | IMPL | MECH | E-LOG | audit information is protected from unauthorized access. |
| 3.3.8[b] | IMPL | MECH | E-LOG | audit information is protected from unauthorized modification. |
| 3.3.8[c] | IMPL | MECH | E-LOG | audit information is protected from unauthorized deletion. |
| 3.3.8[d] | IMPL | MECH | E-LOG | audit logging tools are protected from unauthorized access. |
| 3.3.8[e] | IMPL | MECH | E-LOG | audit logging tools are protected from unauthorized modification. |
| 3.3.8[f] | IMPL | MECH | E-LOG | audit logging tools are protected from unauthorized deletion. |
| 3.3.9[a] | DEF | ASSIST | E-SSP | a subset of privileged users granted access to manage audit logging functionality is defined. |
| 3.3.9[b] | IMPL | MECH | E-LOG | management of audit logging functionality is limited to the defined subset of privileged users. |

### 3.4 Configuration Management

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.4.1[a] | DEF | MECH | E-CFG | a baseline configuration is established. |
| 3.4.1[b] | IMPL | MECH | E-CFG+E-VER | the baseline configuration includes hardware, software, firmware, and documentation. |
| 3.4.1[c] | IMPL | MECH | E-CFG+E-VER | the baseline configuration is maintained (reviewed and updated) throughout the system development life cycle. |
| 3.4.1[d] | DEF | MECH | E-CFG | a system inventory is established. |
| 3.4.1[e] | IMPL | MECH | E-CFG+E-VER | the system inventory includes hardware, software, firmware, and documentation. |
| 3.4.1[f] | IMPL | MECH | E-CFG+E-VER | the inventory is maintained (reviewed and updated) throughout the system development life cycle. |
| 3.4.2[a] | IMPL | MECH | E-CFG+E-VER | security configuration settings for information technology products employed in the system are established and included in the baseline configuration. |
| 3.4.2[b] | IMPL | MECH | E-CFG+E-VER | security configuration settings for information technology products employed in the system are enforced. |
| 3.4.3[a] | IMPL | ASSIST | E-SSP | changes to the system are tracked. |
| 3.4.3[b] | IMPL | ASSIST | E-SSP | changes to the system are reviewed. |
| 3.4.3[c] | IMPL | ASSIST | E-SSP | changes to the system are approved or disapproved. |
| 3.4.3[d] | IMPL | ASSIST | E-SSP | changes to the system are logged. |
| 3.4.4[-] | IMPL | ASSIST | E-SSP | the security impact of changes to the system is analyzed prior to implementation. |
| 3.4.5[a] | DEF | ASSIST | E-SSP | physical access restrictions associated with changes to the system are defined. |
| 3.4.5[b] | IMPL | ORG | E-ORG | physical access restrictions associated with changes to the system are documented. |
| 3.4.5[c] | IMPL | ORG | E-ORG | physical access restrictions associated with changes to the system are approved. |
| 3.4.5[d] | IMPL | ORG | E-ORG | physical access restrictions associated with changes to the system are enforced. |
| 3.4.5[e] | DEF | MECH | E-CFG | logical access restrictions associated with changes to the system are defined. |
| 3.4.5[f] | IMPL | MECH | E-CFG+E-VER | logical access restrictions associated with changes to the system are documented. |
| 3.4.5[g] | IMPL | MECH | E-CFG+E-VER | logical access restrictions associated with changes to the system are approved. |
| 3.4.5[h] | IMPL | MECH | E-CFG+E-VER | logical access restrictions associated with changes to the system are enforced. |
| 3.4.6[a] | IMPL | MECH | E-CFG+E-VER | essential system capabilities are defined based on the principle of least functionality. |
| 3.4.6[b] | IMPL | MECH | E-CFG+E-VER | the system is configured to provide only the defined essential capabilities. |
| 3.4.7[a] | DEF | MECH | E-CFG | essential programs are defined. |
| 3.4.7[b] | DEF | MECH | E-CFG | the use of nonessential programs is defined. |
| 3.4.7[c] | IMPL | MECH | E-CFG+E-VER | the use of nonessential programs is restricted, disabled, or prevented as defined. |
| 3.4.7[d] | DEF | MECH | E-CFG | essential functions are defined. |
| 3.4.7[e] | DEF | MECH | E-CFG | the use of nonessential functions is defined. |
| 3.4.7[f] | IMPL | MECH | E-CFG+E-VER | the use of nonessential functions is restricted, disabled, or prevented as defined. |
| 3.4.7[g] | DEF | MECH | E-CFG | essential ports are defined. |
| 3.4.7[h] | DEF | MECH | E-CFG | the use of nonessential ports is defined. |
| 3.4.7[i] | IMPL | MECH | E-CFG+E-VER | the use of nonessential ports is restricted, disabled, or prevented as defined. |
| 3.4.7[j] | DEF | MECH | E-CFG | essential protocols are defined. |
| 3.4.7[k] | DEF | MECH | E-CFG | the use of nonessential protocols is defined. |
| 3.4.7[l] | IMPL | MECH | E-CFG+E-VER | the use of nonessential protocols is restricted, disabled, or prevented as defined. |
| 3.4.7[m] | DEF | MECH | E-CFG | essential services are defined. |
| 3.4.7[n] | DEF | MECH | E-CFG | the use of nonessential services is defined. |
| 3.4.7[o] | IMPL | MECH | E-CFG+E-VER | the use of nonessential services is restricted, disabled, or prevented as defined. |
| 3.4.8[a] | DEF | MECH | E-CFG | a policy specifying whether whitelisting or blacklisting is to be implemented is specified. |
| 3.4.8[b] | DEF | MECH | E-CFG | the software allowed to execute under whitelisting or denied use under blacklisting is specified. |
| 3.4.8[c] | IMPL | MECH | E-CFG+E-VER | whitelisting to allow the execution of authorized software or blacklisting to prevent the use of unauthorized software is implemented as specified. |
| 3.4.9[a] | DEF | MECH | E-CFG | a policy for controlling the installation of software by users is established. |
| 3.4.9[b] | IMPL | MECH | E-CFG+E-VER | installation of software by users is controlled based on the established policy. |
| 3.4.9[c] | IMPL | MECH | E-CFG+E-VER | installation of software by users is monitored. |

### 3.5 Identification and Authentication

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.5.1[a] | DEF | ASSIST | E-SSP | system users are identified. |
| 3.5.1[b] | DEF | ASSIST | E-SSP | processes acting on behalf of users are identified. |
| 3.5.1[c] | DEF | ASSIST | E-SSP | devices accessing the system are identified. |
| 3.5.2[a] | IMPL | MECH | E-CFG+E-VER | the identity of each user is authenticated or verified as a prerequisite to system access. |
| 3.5.2[b] | IMPL | MECH | E-CFG+E-VER | the identity of each process acting on behalf of a user is authenticated or verified as a prerequisite to system access. |
| 3.5.2[c] | IMPL | MECH | E-CFG+E-VER | the identity of each device accessing or connecting to the system is authenticated or verified as a prerequisite to system access. |
| 3.5.3[a] | DEF | ASSIST | E-SSP | privileged accounts are identified. |
| 3.5.3[b] | IMPL | MECH | E-CFG+E-VER | multifactor authentication is implemented for local access to privileged accounts. |
| 3.5.3[c] | IMPL | MECH | E-CFG+E-VER | multifactor authentication is implemented for network access to privileged accounts. |
| 3.5.3[d] | IMPL | MECH | E-CFG+E-VER | multifactor authentication is implemented for network access to non-privileged accounts. |
| 3.5.4[-] | IMPL | MECH | E-CFG+E-VER | replay-resistant authentication mechanisms are implemented for network account access to privileged and non-privileged accounts. |
| 3.5.5[a] | DEF | MECH | E-CFG | a period within which identifiers cannot be reused is defined. |
| 3.5.5[b] | IMPL | MECH | E-CFG+E-VER | reuse of identifiers is prevented within the defined period. |
| 3.5.6[a] | DEF | ASSIST | E-SSP | a period of inactivity after which an identifier is disabled is defined. |
| 3.5.6[b] | IMPL | ASSIST | E-SSP | identifiers are disabled after the defined period of inactivity. |
| 3.5.7[a] | DEF | MECH | E-CFG | password complexity requirements are defined. |
| 3.5.7[b] | DEF | MECH | E-CFG | password change of character requirements are defined. |
| 3.5.7[c] | IMPL | MECH | E-CFG+E-VER | minimum password complexity requirements as defined are enforced when new passwords are created. |
| 3.5.7[d] | IMPL | MECH | E-CFG+E-VER | minimum password change of character requirements as defined are enforced when new passwords are created. |
| 3.5.8[a] | DEF | MECH | E-CFG | the number of generations during which a password cannot be reused is specified. |
| 3.5.8[b] | IMPL | MECH | E-CFG+E-VER | reuse of passwords is prohibited during the specified number of generations. |
| 3.5.9[-] | IMPL | MECH | E-CFG+E-VER | an immediate change to a permanent password is required when a temporary password is used for system logon. |
| 3.5.10[a] | IMPL | MECH | E-CFG+E-VER | passwords are cryptographically protected in storage. |
| 3.5.10[b] | IMPL | MECH | E-CFG+E-VER | passwords are cryptographically protected in transit. |
| 3.5.11[-] | IMPL | MECH | E-CFG+E-VER | authentication information is obscured during the authentication process. |

### 3.6 Incident Response

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.6.1[a] | DEF | ASSIST | E-SSP | an operational incident-handling capability is established. |
| 3.6.1[b] | IMPL | ASSIST | E-SSP | the operational incident-handling capability includes preparation. |
| 3.6.1[c] | IMPL | ASSIST | E-SSP | the operational incident-handling capability includes detection. |
| 3.6.1[d] | IMPL | ASSIST | E-SSP | the operational incident-handling capability includes analysis. |
| 3.6.1[e] | IMPL | ASSIST | E-SSP | the operational incident-handling capability includes containment. |
| 3.6.1[f] | IMPL | ASSIST | E-SSP | the operational incident-handling capability includes recovery. |
| 3.6.1[g] | IMPL | ASSIST | E-SSP | the operational incident-handling capability includes user response activities. |
| 3.6.2[a] | IMPL | ASSIST | E-SSP | incidents are tracked. |
| 3.6.2[b] | IMPL | ASSIST | E-SSP | incidents are documented. |
| 3.6.2[c] | DEF | ASSIST | E-SSP | authorities to whom incidents are to be reported are identified. |
| 3.6.2[d] | DEF | ASSIST | E-SSP | organizational officials to whom incidents are to be reported are identified. |
| 3.6.2[e] | IMPL | ASSIST | E-SSP | identified authorities are notified of incidents. |
| 3.6.2[f] | IMPL | ASSIST | E-SSP | identified organizational officials are notified of incidents. |
| 3.6.3[-] | IMPL | ORG | E-ORG | the incident response capability is tested. |

### 3.7 Maintenance

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.7.1[-] | IMPL | ASSIST | E-SSP | system maintenance is performed. |
| 3.7.2[a] | IMPL | ASSIST | E-SSP | tools used to conduct system maintenance are controlled. |
| 3.7.2[b] | IMPL | ASSIST | E-SSP | techniques used to conduct system maintenance are controlled. |
| 3.7.2[c] | IMPL | ASSIST | E-SSP | mechanisms used to conduct system maintenance are controlled. |
| 3.7.2[d] | IMPL | ASSIST | E-SSP | personnel used to conduct system maintenance are controlled. |
| 3.7.3[-] | IMPL | ORG | E-ORG | equipment to be removed from organizational spaces for off-site maintenance is sanitized of any CUI. |
| 3.7.4[-] | IMPL | ASSIST | E-SSP | media containing diagnostic and test programs are checked for malicious code before being used in organizational systems that process, store, or transmit CUI. |
| 3.7.5[a] | IMPL | MECH | E-CFG+E-VER | multifactor authentication is used to establish nonlocal maintenance sessions via external network connections. |
| 3.7.5[b] | IMPL | MECH | E-CFG+E-VER | nonlocal maintenance sessions established via external network connections are terminated when nonlocal maintenance is complete. |
| 3.7.6[-] | IMPL | ORG | E-ORG | maintenance personnel without required access authorization are supervised during maintenance activities. |

### 3.8 Media Protection

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.8.1[a] | IMPL | ORG | E-ORG | paper media containing CUI is physically controlled. |
| 3.8.1[b] | IMPL | ORG | E-ORG | digital media containing CUI is physically controlled. |
| 3.8.1[c] | IMPL | ORG | E-ORG | paper media containing CUI is securely stored. |
| 3.8.1[d] | IMPL | ORG | E-ORG | digital media containing CUI is securely stored. |
| 3.8.2[-] | IMPL | ORG | E-ORG | access to CUI on system media is limited to authorized users. |
| 3.8.3[a] | IMPL | ASSIST | E-SSP | system media containing CUI is sanitized or destroyed before disposal. |
| 3.8.3[b] | IMPL | ASSIST | E-SSP | system media containing CUI is sanitized before it is released for reuse. |
| 3.8.4[a] | IMPL | ORG | E-ORG | media containing CUI is marked with applicable CUI markings. |
| 3.8.4[b] | IMPL | ORG | E-ORG | media containing CUI is marked with distribution limitations. |
| 3.8.5[a] | IMPL | ORG | E-ORG | access to media containing CUI is controlled. |
| 3.8.5[b] | IMPL | ORG | E-ORG | accountability for media containing CUI is maintained during transport outside of controlled areas. |
| 3.8.6[-] | IMPL | ASSIST | E-SSP | the confidentiality of CUI stored on digital media is protected during transport using cryptographic mechanisms or alternative physical safeguards. |
| 3.8.7[-] | IMPL | ASSIST | E-SSP | the use of removable media on system components is controlled. |
| 3.8.8[-] | IMPL | ASSIST | E-SSP | the use of portable storage devices is prohibited when such devices have no identifiable owner. |
| 3.8.9[-] | IMPL | ASSIST | E-SSP | the confidentiality of backup CUI is protected at storage locations. |

### 3.9 Personnel Security

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.9.1[-] | IMPL | ORG | E-ORG | individuals are screened prior to authorizing access to organizational systems containing CUI. |
| 3.9.2[a] | DEF | ORG | E-ORG | a policy and/or process for terminating system access and any credentials coincident with personnel actions is established. |
| 3.9.2[b] | IMPL | ASSIST | E-SSP | system access and credentials are terminated consistent with personnel actions such as termination or transfer. |
| 3.9.2[c] | IMPL | ORG | E-ORG | the system is protected during and after personnel transfer actions. |

### 3.10 Physical Protection

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.10.1[a] | DEF | ORG | E-ORG | authorized individuals allowed physical access are identified. |
| 3.10.1[b] | IMPL | ORG | E-ORG | physical access to organizational systems is limited to authorized individuals. |
| 3.10.1[c] | IMPL | ORG | E-ORG | physical access to equipment is limited to authorized individuals. |
| 3.10.1[d] | IMPL | ORG | E-ORG | physical access to operating environments is limited to authorized individuals. |
| 3.10.2[a] | IMPL | ORG | E-ORG | the physical facility where organizational systems reside is protected. |
| 3.10.2[b] | IMPL | ORG | E-ORG | the support infrastructure for organizational systems is protected. |
| 3.10.2[c] | IMPL | ORG | E-ORG | the physical facility where organizational systems reside is monitored. |
| 3.10.2[d] | IMPL | ORG | E-ORG | the support infrastructure for organizational systems is monitored. |
| 3.10.3[a] | IMPL | ORG | E-ORG | visitors are escorted. |
| 3.10.3[b] | IMPL | ORG | E-ORG | visitor activity is monitored. |
| 3.10.4[-] | IMPL | ORG | E-ORG | audit logs of physical access are maintained. |
| 3.10.5[a] | DEF | ORG | E-ORG | physical access devices are identified. |
| 3.10.5[b] | IMPL | ORG | E-ORG | physical access devices are controlled. |
| 3.10.5[c] | IMPL | ORG | E-ORG | physical access devices are managed. |
| 3.10.6[a] | IMPL | ORG | E-ORG | safeguarding measures for CUI are defined for alternate work sites. |
| 3.10.6[b] | IMPL | ORG | E-ORG | safeguarding measures for CUI are enforced for alternate work sites. |

### 3.11 Risk Assessment

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.11.1[a] | DEF | ORG | E-ORG | the frequency to assess risk to organizational operations, organizational assets, and individuals is defined. |
| 3.11.1[b] | IMPL | ORG | E-ORG | risk to organizational operations, organizational assets, and individuals resulting from the operation of an organizational system that processes, stores, or transmits CUI is assessed with the defined frequency. |
| 3.11.2[a] | DEF | ASSIST | E-SSP | the frequency to scan for vulnerabilities in organizational systems and applications is defined. |
| 3.11.2[b] | IMPL | ASSIST | E-SSP | vulnerability scans are performed on organizational systems with the defined frequency. |
| 3.11.2[c] | IMPL | ASSIST | E-SSP | vulnerability scans are performed on applications with the defined frequency. |
| 3.11.2[d] | DEF | MECH | E-PKG | vulnerability scans are performed on organizational systems when new vulnerabilities are identified. |
| 3.11.2[e] | DEF | MECH | E-PKG | vulnerability scans are performed on applications when new vulnerabilities are identified. |
| 3.11.3[a] | DEF | MECH | E-PKG | vulnerabilities are identified. |
| 3.11.3[b] | IMPL | ASSIST | E-SSP | vulnerabilities are remediated in accordance with risk assessments. |

### 3.12 Security Assessment

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.12.1[a] | DEF | ORG | E-ORG | the frequency of security control assessments is defined. |
| 3.12.1[b] | IMPL | ASSIST | E-SSP | security controls are assessed with the defined frequency to determine if the controls are effective in their application. |
| 3.12.2[a] | DEF | ASSIST | E-SSP | deficiencies and vulnerabilities to be addressed by the plan of action are identified. |
| 3.12.2[b] | IMPL | ASSIST | E-SSP | a plan of action is developed to correct identified deficiencies and reduce or eliminate identified vulnerabilities. |
| 3.12.2[c] | IMPL | ASSIST | E-SSP | the plan of action is implemented to correct identified deficiencies and reduce or eliminate identified vulnerabilities. |
| 3.12.3[-] | IMPL | ASSIST | E-SSP | security controls are monitored on an ongoing basis to ensure the continued effectiveness of those controls. |
| 3.12.4[a] | IMPL | ASSIST | E-SSP | a system security plan is developed. |
| 3.12.4[b] | IMPL | ASSIST | E-SSP | the system boundary is described and documented in the system security plan. |
| 3.12.4[c] | IMPL | ASSIST | E-SSP | the system environment of operation is described and documented in the system security plan. |
| 3.12.4[d] | DEF | ASSIST | E-SSP | the security requirements identified and approved by the designated authority as non-applicable are identified. |
| 3.12.4[e] | IMPL | ASSIST | E-SSP | the method of security requirement implementation is described and documented in the system security plan. |
| 3.12.4[f] | IMPL | ASSIST | E-SSP | the relationship with or connection to other systems is described and documented in the system security plan. |
| 3.12.4[g] | DEF | ASSIST | E-SSP | the frequency to update the system security plan is defined. |
| 3.12.4[h] | IMPL | ASSIST | E-SSP | system security plan is updated with the defined frequency. |

### 3.13 System and Communications Protection

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.13.1[a] | DEF | ASSIST | E-SSP | the external system boundary is defined. |
| 3.13.1[b] | DEF | ASSIST | E-SSP | key internal system boundaries are defined. |
| 3.13.1[c] | IMPL | MECH | E-CFG+E-VER | communications are monitored at the external system boundary. |
| 3.13.1[d] | IMPL | MECH | E-CFG+E-VER | communications are monitored at key internal boundaries. |
| 3.13.1[e] | IMPL | MECH | E-CFG+E-VER | communications are controlled at the external system boundary. |
| 3.13.1[f] | IMPL | MECH | E-CFG+E-VER | communications are controlled at key internal boundaries. |
| 3.13.1[g] | IMPL | MECH | E-CFG+E-VER | communications are protected at the external system boundary. |
| 3.13.1[h] | IMPL | MECH | E-CFG+E-VER | communications are protected at key internal boundaries. |
| 3.13.2[a] | DEF | ASSIST | E-SSP | architectural designs that promote effective information security are identified. |
| 3.13.2[b] | DEF | ASSIST | E-SSP | software development techniques that promote effective information security are identified. |
| 3.13.2[c] | DEF | ASSIST | E-SSP | systems engineering principles that promote effective information security are identified. |
| 3.13.2[d] | IMPL | MECH | E-CFG+E-VER | identified architectural designs that promote effective information security are employed. |
| 3.13.2[e] | IMPL | MECH | E-CFG+E-VER | identified software development techniques that promote effective information security are employed. |
| 3.13.2[f] | IMPL | MECH | E-CFG+E-VER | identified systems engineering principles that promote effective information security are employed. |
| 3.13.3[a] | DEF | MECH | E-CFG | user functionality is identified. |
| 3.13.3[b] | DEF | MECH | E-CFG | system management functionality is identified. |
| 3.13.3[c] | IMPL | MECH | E-CFG+E-VER | user functionality is separated from system management functionality. |
| 3.13.4[-] | IMPL | MECH | E-CFG+E-VER | unauthorized and unintended information transfer via shared system resources is prevented. |
| 3.13.5[a] | DEF | ASSIST | E-SSP | publicly accessible system components are identified. |
| 3.13.5[b] | IMPL | MECH | E-CFG+E-VER | subnetworks for publicly accessible system components are physically or logically separated from internal networks. |
| 3.13.6[a] | IMPL | MECH | E-CFG+E-VER | network communications traffic is denied by default. |
| 3.13.6[b] | IMPL | MECH | E-CFG+E-VER | network communications traffic is allowed by exception. |
| 3.13.7[-] | IMPL | MECH | E-CFG+E-VER | remote devices are prevented from simultaneously establishing non-remote connections with the system and communicating via some other connection to resources in external networks (i.e., split tunneling). |
| 3.13.8[a] | DEF | MECH | E-CFG | cryptographic mechanisms intended to prevent unauthorized disclosure of CUI are identified. |
| 3.13.8[b] | DEF | ASSIST | E-SSP | alternative physical safeguards intended to prevent unauthorized disclosure of CUI are identified. |
| 3.13.8[c] | IMPL | MECH | E-CFG+E-VER | either cryptographic mechanisms or alternative physical safeguards are implemented to prevent unauthorized disclosure of CUI during transmission. |
| 3.13.9[a] | DEF | MECH | E-CFG | a period of inactivity to terminate network connections associated with communications sessions is defined. |
| 3.13.9[b] | IMPL | MECH | E-CFG+E-VER | network connections associated with communications sessions are terminated at the end of the sessions. |
| 3.13.9[c] | IMPL | MECH | E-CFG+E-VER | network connections associated with communications sessions are terminated after the defined period of inactivity. |
| 3.13.10[a] | IMPL | MECH | E-CFG+E-VER | cryptographic keys are established whenever cryptography is employed. |
| 3.13.10[b] | IMPL | MECH | E-CFG+E-VER | cryptographic keys are managed whenever cryptography is employed. |
| 3.13.11[-] | IMPL | MECH | E-CFG+E-VER | FIPS-validated cryptography is employed to protect the confidentiality of CUI. |
| 3.13.12[a] | DEF | ASSIST | E-SSP | collaborative computing devices are identified. |
| 3.13.12[b] | IMPL | MECH | E-CFG+E-VER | collaborative computing devices provide indication to users of devices in use. |
| 3.13.12[c] | IMPL | MECH | E-CFG+E-VER | remote activation of collaborative computing devices is prohibited. |
| 3.13.13[a] | IMPL | MECH | E-CFG+E-VER | use of mobile code is controlled. |
| 3.13.13[b] | IMPL | MECH | E-CFG+E-VER | use of mobile code is monitored. |
| 3.13.14[a] | IMPL | MECH | E-CFG+E-VER | use of Voice over Internet Protocol (VoIP) technologies is controlled. |
| 3.13.14[b] | IMPL | MECH | E-CFG+E-VER | use of Voice over Internet Protocol (VoIP) technologies is monitored. |
| 3.13.15[-] | IMPL | MECH | E-CFG+E-VER | the authenticity of communications sessions is protected. |
| 3.13.16[-] | IMPL | MECH | E-CFG+E-VER | the confidentiality of CUI at rest is protected. |

### 3.14 System and Information Integrity

| objective | kind | class | evidence | text |
|---|---|---|---|---|
| 3.14.1[a] | DEF | MECH | E-CFG | the time within which to identify system flaws is specified. |
| 3.14.1[b] | IMPL | MECH | E-CFG+E-VER | system flaws are identified within the specified time frame. |
| 3.14.1[c] | DEF | ASSIST | E-SSP | the time within which to report system flaws is specified. **Our remark:** until 2026-08-22 this said MECH and E-CFG. |
| 3.14.1[d] | IMPL | ASSIST | E-SSP | system flaws are reported within the specified time frame. **Our remark:** until 2026-08-22 this said MECH and E-CFG+E-VER. |
| 3.14.1[e] | DEF | MECH | E-CFG | the time within which to correct system flaws is specified. |
| 3.14.1[f] | IMPL | MECH | E-CFG+E-VER | system flaws are corrected within the specified time frame. |
| 3.14.2[a] | DEF | MECH | E-CFG | designated locations for malicious code protection are identified. |
| 3.14.2[b] | IMPL | MECH | E-CFG+E-VER | protection from malicious code at designated locations is provided. |
| 3.14.3[a] | DEF | ASSIST | E-SSP | response actions to system security alerts and advisories are identified. |
| 3.14.3[b] | IMPL | ASSIST | E-SSP | system security alerts and advisories are monitored. |
| 3.14.3[c] | IMPL | ASSIST | E-SSP | actions in response to system security alerts and advisories are taken. |
| 3.14.4[-] | IMPL | MECH | E-CFG+E-VER | malicious code protection mechanisms are updated when new releases are available. |
| 3.14.5[a] | DEF | MECH | E-CFG | the frequency for malicious code scans is defined. |
| 3.14.5[b] | IMPL | MECH | E-CFG+E-VER | malicious code scans are performed with the defined frequency. |
| 3.14.5[c] | IMPL | MECH | E-CFG+E-VER | real-time malicious code scans of files from external sources as files are downloaded, opened, or executed are performed. |
| 3.14.6[a] | IMPL | MECH | E-CFG+E-VER | the system is monitored to detect attacks and indicators of potential attacks. |
| 3.14.6[b] | IMPL | MECH | E-CFG+E-VER | inbound communications traffic is monitored to detect attacks and indicators of potential attacks. |
| 3.14.6[c] | IMPL | MECH | E-CFG+E-VER | outbound communications traffic is monitored to detect attacks and indicators of potential attacks. |
| 3.14.7[a] | DEF | ASSIST | E-SSP | authorized use of the system is defined. |
| 3.14.7[b] | DEF | ASSIST | E-SSP | unauthorized use of the system is identified. |
