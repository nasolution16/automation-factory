# Package Sorting Function

## Objective
This function determines how packages should be sorted in a robotic automation system based on their dimensions and mass.

## Rules

A package is considered:

- **Bulky** if:
  - Volume (width × height × length) ≥ 1,000,000 cm³, OR
  - Any dimension ≥ 150 cm

- **Heavy** if:
  - Mass ≥ 20 kg

## Sorting Logic

- **STANDARD**: Not bulky and not heavy
- **SPECIAL**: Either bulky OR heavy
- **REJECTED**: Both bulky AND heavy

## Implementation

The function:

```python
sort(width, height, length, mass)