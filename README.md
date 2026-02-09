# Balloon Festival Management System

A Python implementation for managing pilot teams in an international hot air balloon festival. This application tracks balloon status, calculates dynamic wind speeds, and manages balloon stability for competitive inspections.

## Features

- **Stability Tracking**: Real-time monitoring of balloon stability based on dynamic wind conditions.
- **Advanced Wind Modeling**: Calculates cumulative wind speed dissipation at any altitude.
- **Competitive Inspection**: Automated inspection logic to identify top-performing balloons relative to competitors.
- **Command-Line Interface**: Simple text-based interface for registering balloon actions and weather updates.
- **Robust Validation**: Ensures all altitude and speed constraints are met before processing operations.

## Project Description

You're managing a team of pilots participating in an international hot air balloon festival. Balloons ascend, descend, and periodically update their altitudes. Judges inspect balloons periodically, rewarding stable balloons flying at or above the highest stable competitor altitude.

### Balloon Stability Rules

- **Initial State**: Balloons are stable by default upon ascending.
- **Threshold**: Balloons become immediately unstable if wind speed at their altitude exceeds a fixed threshold of **15 m/s** (exclusive). The balloon on the ground is excluded from the competition, so this rule does not apply to it.
- **Recovery**: An unstable balloon can regain stability if it continuously remains at an altitude with safe wind speeds (below threshold) for at least **300 seconds** (inclusive).

### Wind Speed Calculation

Wind speed at a given altitude is a sum of wind speeds at different altitudes, where each wind speed dissipates upward and downward according to the formula:

```
WindSpeed(h) = Σ [ WindSpeedAtAltitude / (1 + ((h - WindAltitude) / 100)²) ]
```

Where:

- **h**: The balloon's current altitude.
- **WindSpeedAtAltitude**: The defined wind speed at a specific reference altitude.
- **WindAltitude**: The reference altitude where the wind speed was measured.

## API Reference

### `BalloonFestival` Class

#### `__init__(yourBalloonNames: list[string])`

- Initializes with a list of unique balloon names belonging to your team.

#### `BalloonAscended(timestamp: float, balloonName: string, altitude: float) -> bool`

- Registers a balloon's ascent or altitude update.
- Returns `True` if successful, `False` otherwise.
- **Constraints**: `0 ≤ altitude < 2^15`

#### `BalloonDescended(timestamp: float, balloonName: string) -> bool`

- Registers a balloon's descent to the ground.
- Fails if the balloon is not currently flying.
- Stability is fully reset to default after descending.

#### `SetWindSpeed(timestamp: float, altitude: float, windSpeed: float) -> bool`

- Updates wind speed centered at a specific altitude.
- **Constraints**: `0 ≤ altitude < 2^15`, `0 ≤ windSpeed < 25`

#### `InspectBalloons(timestamp: float) -> list[string]`

- Performs inspection and returns sorted names of stable team balloons flying at or above the altitude of the highest stable competitor.
- Returns empty list if none qualify.

## General Constraints & Implementation Notes

- **Timestamps**: Floating-point values (seconds since Unix Epoch) valid to millisecond precision. Guaranteed to be positive, globally ever-increasing, and fit into 32 bits.
- **Altitudes**: Meters, floating-point, valid to millimeter precision.
- **Speeds**: Meters per second, floating-point, valid to millimeter per second precision.
- **Instruction Limit**: `1 ≤ N ≤ 2^15` (total number of instructions).
- **Operations**: If a constraint is violated, the operation must fail.

## Tech Stack

- **Python**: Core programming language.
- **sys**: Standard library for system-level operations and terminal I/O.
- **typing**: Type hinting for improved code maintenance and readability.
- **types (SimpleNamespace)**: For flexible, object-like data structuring.

## Input Format

The application processes commands in the following format:

- `Init <balloonName1> <balloonName2> ...`
- `BalloonAscended <timestamp> <balloonName> <altitude>`
- `BalloonDescended <timestamp> <balloonName>`
- `SetWindSpeed <timestamp> <altitude> <windSpeed>`
- `InspectBalloons <timestamp>`

## Sample Case

See the full sample input, expected output, and walkthrough in [sample-case.md](sample-case.md).
