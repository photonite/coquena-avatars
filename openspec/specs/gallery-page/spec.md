# gallery-page Specification

## Purpose

Lets anyone find, download and share their animal avatar, and lets developers see how to use the library, without installing anything.

## Requirements

### Requirement: Avatar for a typed name
The page SHALL show the avatar for the typed name as the visitor types, together with the animal's name. It SHALL be the same avatar that the library gives for that text.

#### Scenario: Typing a name
- **WHEN** the visitor types `Ana`
- **THEN** the page shows the avatar that the library returns for `Ana`, with the animal's name

#### Scenario: Empty name
- **WHEN** the name box is empty
- **THEN** the page shows an example avatar and invites the visitor to type a name

### Requirement: Choosing a color
The page SHALL let the visitor choose one of the 8 paper colors or the natural colors (`original`), or return to the color the name gives.

#### Scenario: Color chosen
- **WHEN** the visitor chooses red
- **THEN** the same animal is shown in red

#### Scenario: Back to the name's color
- **WHEN** the visitor chooses the "from the name" option
- **THEN** the avatar returns to the color the library gives for that name

### Requirement: Choosing a style
The page SHALL let the visitor switch between the face, small and full styles, starting with full.

#### Scenario: Style changed
- **WHEN** the visitor chooses the face style
- **THEN** the same animal is shown in the same color, in the face style

### Requirement: Downloading the avatar
The page SHALL let the visitor download the shown avatar as an SVG file or as a 512 by 512 pixel PNG with a transparent background, and SHALL show the credit line beside the download.

#### Scenario: PNG download
- **WHEN** the visitor downloads the PNG
- **THEN** the file is 512 by 512 pixels, shows the same avatar and is transparent outside the circle

#### Scenario: SVG download
- **WHEN** the visitor downloads the SVG
- **THEN** the file is exactly the SVG that the library returns for the visitor's choices

### Requirement: Sharing a link
The page SHALL give a link that opens with the same name, color and style.

#### Scenario: Shared link opened
- **WHEN** someone opens a link copied for the name `Ana` in red
- **THEN** the page shows the red avatar for `Ana`

#### Scenario: Damaged link
- **WHEN** a link holds an unknown color or style
- **THEN** the page ignores that value and still shows the avatar for the name

#### Scenario: Copying isn't allowed
- **WHEN** the browser refuses to copy
- **THEN** the page shows the link as text that the visitor can select

### Requirement: Browsing all animals
The page SHALL show every animal in the library with its name, in a tab of its own with its own color and style choices, starting with natural colors, and SHALL open any of them larger when chosen.

#### Scenario: Switching tabs
- **WHEN** the visitor chooses red for the avatar, then blue in the animals tab, and returns
- **THEN** the list was shown in natural colors and then in blue, and the avatar is still red

#### Scenario: Animal opened
- **WHEN** the visitor chooses the ñandú
- **THEN** a larger ñandú opens with its name, and can be closed with a button or the Escape key

### Requirement: Code for developers
The page SHALL show, in a tab of its own, the install command and a working JavaScript and React example, with a way to copy them, and SHALL explain every parameter of the function and every prop of the component.

#### Scenario: Example copied
- **WHEN** a developer runs the example as shown
- **THEN** it gives the avatar for `user-123` in the face style and its natural colors

#### Scenario: Parameters explained
- **WHEN** the visitor opens the React example
- **THEN** each prop is listed with what it does, whether it is required, and its valid values or default

### Requirement: Spanish and English
The page SHALL be complete in Spanish and in English, starting in Spanish when that is the browser's preferred language and in English otherwise, and SHALL let the visitor switch.

#### Scenario: Spanish browser
- **WHEN** a visitor whose browser prefers Spanish opens the page
- **THEN** all text, animal names and image descriptions are in Spanish

#### Scenario: Switching
- **WHEN** the visitor switches to English
- **THEN** all text changes to English, animals show their English name with the local one, and the typed name, color and style stay

### Requirement: Visitor privacy
The page SHALL NOT send the typed name anywhere, use cookies or tracking, or load anything from another site.

#### Scenario: Name typed
- **WHEN** the visitor types a name, changes options and downloads the avatar
- **THEN** the browser makes no request that contains the name, and none to another site

### Requirement: Usable by everyone
The page SHALL work with a keyboard alone, with a screen reader, and on screens as narrow as 320 pixels.

#### Scenario: Keyboard only
- **WHEN** the visitor uses only the keyboard
- **THEN** every control can be reached and used, with a visible focus mark

#### Scenario: Narrow screen
- **WHEN** the page is opened on a screen 320 pixels wide
- **THEN** nothing is cut off and the page doesn't scroll sideways

### Requirement: Published only when tests pass
The page SHALL be published from the `main` branch only after the library's tests pass.

#### Scenario: Failing test
- **WHEN** a push to `main` makes a test fail
- **THEN** the published page stays as it was
