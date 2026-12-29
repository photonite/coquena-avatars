# Spec Delta

## ADDED Requirements

### Requirement: Adding an animal keeps other avatars
When an animal is added to a set, each seed SHALL either keep its animal or get the added one.

#### Scenario: One animal added
- **WHEN** many seeds are tried with a set, and again after one animal is added to it
- **THEN** every seed whose animal changed now has the added animal

#### Scenario: Few seeds change
- **WHEN** one animal is added to a set of 57
- **THEN** fewer than 4% of 5,000 seeds change animal

### Requirement: Removing an animal keeps other avatars
When an animal is removed from a set, only the seeds that had that animal SHALL change.

#### Scenario: One animal removed
- **WHEN** many seeds are tried with a set, and again after one animal is removed from it
- **THEN** every seed that had another animal keeps it

### Requirement: Order and labels don't matter
The chosen animal SHALL NOT depend on the order of the animals in the set or on the labels the caller gives them.

#### Scenario: Reordered set
- **WHEN** the same animals are passed in a different order
- **THEN** every seed gets the same avatar

#### Scenario: Different label
- **WHEN** the caller passes the `lagarto-overo` animal under the label `lagartoOvero`
- **THEN** every seed gets the same avatar as with the original label

### Requirement: Color doesn't depend on the set
The color chosen by the seed SHALL be the same whichever animals are in the set.

#### Scenario: Different sets
- **WHEN** the same seed is used with the full face style and with a set of two animals
- **THEN** both avatars have the same color

### Requirement: Animals are shared out evenly
The function SHALL give each animal in a full style a similar share of seeds.

#### Scenario: Many seeds
- **WHEN** 20,000 different seeds are tried with a full style
- **THEN** every animal gets between 75% and 125% of an equal share
