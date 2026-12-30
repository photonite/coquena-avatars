# Spec Delta

## ADDED Requirements

### Requirement: Animals belong to Argentina
Every animal in the set SHALL be a species that lives in Argentina or its waters, wild, reintroduced or as a traditional domestic animal.

#### Scenario: Escaped birds only
- **WHEN** a species is only known in Argentina from escaped birds, such as the blue-and-yellow macaw
- **THEN** it isn't added

#### Scenario: Reintroduced species
- **WHEN** a species died out in Argentina and breeds there again after a release, such as the red-and-green macaw
- **THEN** it can be added
