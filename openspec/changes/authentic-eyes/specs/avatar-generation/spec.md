# Spec Delta

## ADDED Requirements

### Requirement: Eyes match the real animal
Each animal's eyes and brows SHALL follow the shape, relative size, position and tilt seen in its real species, simplified to origami folds, in every style. An animal SHALL look stern only when the real species does.

#### Scenario: Species without a frown
- **WHEN** the guanaco is shown in the face style next to reference photos of a guanaco
- **THEN** its eyes are large, dark and rounded, and no lid slopes down toward the nose like a frown

#### Scenario: Species with a natural tilt
- **WHEN** the puma is shown next to reference photos of a puma
- **THEN** the tilt of its eyes matches the photos and the eyes are open

#### Scenario: Species that really looks stern
- **WHEN** the `aguila-harpia` is shown next to reference photos of a harpy eagle
- **THEN** it keeps the stern brow seen in the photos

#### Scenario: Small sizes
- **WHEN** a face-style avatar is shown at 20 pixels, or a small-style avatar at 28 pixels
- **THEN** each eye that the drawing shows can still be told apart from the face around it

### Requirement: Body matches the real animal
Each animal's build, face shape, ears, horns, bill, crest and markings SHALL follow its real species, simplified to origami folds, in every style that shows them. In the `original` color, its main colors SHALL follow the species too.

#### Scenario: Build
- **WHEN** the `aguara-guazu` is shown in the full style next to reference photos of a maned wolf
- **THEN** its legs are long and bent, and only their lower part is dark

#### Scenario: Ears
- **WHEN** the `vizcacha` is shown next to reference photos of a plains viscacha
- **THEN** its ears are short and rounded, not long like a rabbit's

#### Scenario: Ear tufts
- **WHEN** the `nacurutu` is shown next to reference photos of a great horned owl
- **THEN** its dark ear tufts stand on the crown, apart from its brows

#### Scenario: Bill
- **WHEN** the `carpintero-gigante` is shown next to reference photos of a Magellanic woodpecker
- **THEN** its bill is dark

#### Scenario: Markings
- **WHEN** the `gato-montes` is shown in the full style next to reference photos of a Geoffroy's cat
- **THEN** its body has small dark spots, and its tail has bands

#### Scenario: Natural color
- **WHEN** the `pecho-colorado` is shown in the `original` color next to reference photos of a male
- **THEN** its body is nearly black and its breast is red

### Requirement: Similar animals can be told apart
Animals of similar species SHALL differ in the shapes or markings that separate those species in life, so that they can be told apart in any color.

#### Scenario: Same color
- **WHEN** the `llama` and the `alpaca` are shown in the face style in the same color
- **THEN** the llama has a long bare face with a small tuft, and the alpaca a short face wrapped in wool
