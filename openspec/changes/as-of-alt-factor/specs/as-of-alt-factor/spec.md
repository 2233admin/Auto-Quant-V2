## Purpose

Gives an Agent a file-backed way to attach point-in-time alternative
features to a locked decision clock and inspect untrusted association,
without promoting those numbers into AutoQuant Core evidence.

## ADDED Requirements

### Requirement: Feature rows declare asset and as-of time
The experiment path SHALL accept only feature rows that name an asset
identifier and an `as_of` timestamp. The `as_of` value is the instant the
feature was knowable, not the event the feature describes.

#### Scenario: Valid feature row is accepted
- **WHEN** a row provides `asset`, `as_of`, `name`, and a numeric `value`
- **THEN** the path retains the row for joining

#### Scenario: Row without as-of is rejected
- **WHEN** a row omits `as_of` or supplies a non-timestamp
- **THEN** the path rejects the file and writes no association output

### Requirement: Join is backward as-of only
For each decision-bar row, the path SHALL attach the latest feature row
whose asset matches and whose `as_of` is less than or equal to that bar's
timestamp. It MUST NOT use a later `as_of`.

#### Scenario: Earlier feature attaches
- **WHEN** a DEMO bar at `2024-01-10` has a feature `as_of=2024-01-09`
- **THEN** that feature value is attached to the bar

#### Scenario: Future feature is invisible
- **WHEN** a DEMO bar at `2024-01-10` has only a feature `as_of=2024-01-11`
- **THEN** that bar has a missing feature value

### Requirement: Missing joins stay missing
The path MUST NOT forward-fill, back-fill, interpolate, or invent a
feature value when no eligible `as_of` exists.

#### Scenario: Unmatched bar stays empty
- **WHEN** an asset has decision bars and no feature row with
  `as_of <= timestamp`
- **THEN** the joined feature cell is empty and the run continues

### Requirement: Output is untrusted
The path SHALL label every association artifact as untrusted engine or
experiment output with no Run, Judge, Report, selection, or trading
authority.

#### Scenario: Artifact carries no authority
- **WHEN** the path writes an association file
- **THEN** the file declares `kind` as untrusted experiment output and
  `authority` as `none`

### Requirement: Files remain authority
The durable input SHALL be the feature file and the locked decision-clock
file. An optional QuestDB instance MAY accelerate as-of queries. The path
MUST still be able to produce the same join from files when QuestDB is
absent.

#### Scenario: Join works without QuestDB
- **WHEN** QuestDB is not running
- **THEN** the path still joins from the feature file and decision-clock
  file

#### Scenario: QuestDB cannot replace files
- **WHEN** QuestDB contains rows that are not in the feature file
- **THEN** those rows MUST NOT appear in the association artifact

### Requirement: Price engines stay out of this path
The as-of path MUST NOT import AutoQuant Core, Hikyuu, qteasy, or AKQuant
to produce alternative-feature joins.

#### Scenario: Adapter source stays isolated
- **WHEN** the as-of adapter source is inspected
- **THEN** it has no import of `autoquant`, `hikyuu`, `qteasy`, or
  `akquant`
