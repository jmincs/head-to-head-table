# Approach
This script takes JSON data containing win/loss records between teams and creates a head-to-head readable table.

## build_matrix
### Input Transformation
* Loads team win/loss data from JSON format
* Extracts and alphabetically sorts team names for consistent presentation
### Matrix Construction
* Uses nested loops to process every possible team matchup (O(n^2) complexity)
* Handles the edge case where a team is compared against itself (diagonal entries)
* Builds a 2D matrix representing the complete head-to-head data
* Adds descriptive headers at both top and bottom for visual clarity

## print_matrix
### Layout Calculation
* Dynamically determines optimal column widths based on actual data content
* Creates clean horizontal borders that separate rows for improved readability
### Display Features
* Right-aligns numerical values for easier comparison and scanning
* Maintains consistent spacing throughout the table
* Automatic column sizing adapts to any team name lengths
* Clear visual separation between headers and data

## Sample Output
```
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|  Tm | BRO | BSN | CHC | CIN | NYG | PHI | PIT | STL |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| BRO |  -- |  10 |  15 |  15 |  14 |  14 |  15 |  11 |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| BSN |  12 |  -- |  13 |  13 |  13 |  14 |  12 |   9 |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| CHC |   7 |   9 |  -- |  12 |   7 |  16 |   8 |  10 |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| CIN |   7 |   9 |  10 |  -- |  13 |  13 |  13 |   8 |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| NYG |   8 |   9 |  15 |   9 |  -- |  12 |  15 |  13 |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| PHI |   8 |   8 |   6 |   9 |  10 |  -- |  13 |   8 |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| PIT |   7 |  10 |  14 |   9 |   7 |   9 |  -- |   6 |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| STL |  11 |  13 |  12 |  14 |   9 |  14 |  16 |  -- |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|  Tm | BRO | BSN | CHC | CIN | NYG | PHI | PIT | STL |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|
```
