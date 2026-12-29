# react-avatar Specification

## Purpose

Lets React apps show the avatar for a seed as an accessible image, without handling SVG strings themselves.

## Requirements

### Requirement: Show the avatar for a seed
The component SHALL show, as an image, the same avatar that the core function returns for the same seed and the set of animals given as `variant`.

#### Scenario: Full style
- **WHEN** the component is rendered with seed `user-123` and the face style as `variant`
- **THEN** the image content is exactly the SVG that the core function returns for `user-123` and the face style

#### Scenario: Chosen animals
- **WHEN** the component is rendered with a `variant` holding only the llama
- **THEN** the image is one of the llama's avatars

### Requirement: Square size
The component SHALL render a square image whose side is the given size in pixels, or 40 pixels when no size is given.

#### Scenario: Size given
- **WHEN** the component is rendered with size 64
- **THEN** the image width and height are both 64

#### Scenario: No size
- **WHEN** the component is rendered without a size
- **THEN** the image width and height are both 40

### Requirement: Alternative text
The component SHALL mark the image as decorative by default and SHALL use the caller's alternative text when it is given.

#### Scenario: Default
- **WHEN** the component is rendered without alternative text
- **THEN** the image has empty alternative text, so screen readers skip it

#### Scenario: Text given
- **WHEN** the component is rendered with alternative text `Ana`
- **THEN** the image has the alternative text `Ana`

### Requirement: Image attributes
The component SHALL pass other image attributes, including class name, CSS style and event handlers, to the image, and SHALL NOT let them replace the avatar itself.

#### Scenario: CSS style and class name
- **WHEN** the component is rendered with a class name and a CSS style object
- **THEN** both are applied to the image

#### Scenario: Conflicting source
- **WHEN** an image source is passed among the attributes
- **THEN** the image still shows the seed's avatar

### Requirement: Server rendering
The component SHALL render on the server without browser APIs and SHALL give the same markup each time for the same input.

#### Scenario: Rendered twice on the server
- **WHEN** the component is rendered twice to a string in Node.js with the same input
- **THEN** both strings are identical

### Requirement: React stays optional
The package SHALL work without React for people who don't import the component.

#### Scenario: No React installed
- **WHEN** the package is installed in a project without React and only the core function and a style are imported
- **THEN** installation adds no React package and the import works

### Requirement: Optional color
The component SHALL accept an optional color and show the same avatar that the core function returns for that seed, set of animals and color.

#### Scenario: Color given
- **WHEN** the component is rendered with seed `user-123`, the face style and color `red`
- **THEN** the image content is exactly the SVG that the core function returns for the same seed, style and color

#### Scenario: No color
- **WHEN** the component is rendered without a color
- **THEN** the seed chooses the color, as in the core function
