# Package Sorter - Robotic Automation System
Python implementation of a package sorting system for Smarter Technology's robotic automation factory.

## Problem Description

The system sorts packages into three stacks based on their dimensions and mass:
- **STANDARD**: Packages that are neither bulky nor heavy
- **SPECIAL**: Packages that are either bulky OR heavy
- **REJECTED**: Packages that are both bulky AND heavy

### Sorting Criteria
**Bulky Package** - A package is bulky if:
- Volume (Width × Height × Length) ≥ 1,000,000 cm³, OR
- Any dimension ≥ 150 cm
**Heavy Package** - A package is heavy if:
- Mass ≥ 20 kg

## Installation

No external dependencies required. Python 3.6+ is needed.

```bash
git clone https://github.com/prameelar1507/core_engg.git
cd core_engg
```

## Usage

### Command Line

```bash
# With arguments
python package_sorter.py 
Enter width (cm): <width>
Enter height (cm): <height>
Enter length (cm): <length> 
Enter mass (kg): <mass>


# Examples:
python package_sorter.py 
Enter width (cm): 10
Enter height (cm): 10
Enter length (cm): 150
Enter mass (kg): 5
# Output: SPECIAL

python package_sorter.py
Enter width (cm): 100
Enter height (cm): 10
Enter length (cm): 20
Enter mass (kg): 10
# Output: STANDARD


### As a Module
```python
from package_sorter import sort

# Standard package
result = sort(10, 10, 10, 5)  # Returns: "STANDARD"

# Bulky package (dimension >= 150)
result = sort(150, 10, 10, 5)  # Returns: "SPECIAL"

# Heavy package (mass >= 20)
result = sort(10, 10, 10, 20)  # Returns: "SPECIAL"

# Rejected package (bulky AND heavy)
result = sort(150, 150, 150, 20)  # Returns: "REJECTED"
```

## Running Tests

Execute the test suite:

```bash
python test_package_sorter.py
```

## Test Coverage

The test suite covers:
- ✓ Standard packages (not bulky, not heavy)
- ✓ Bulky packages by volume (≥ 1,000,000 cm³)
- ✓ Heavy packages (mass ≥ 20 kg)
- ✓ Rejected packages (both bulky and heavy)
- ✓ Edge cases (boundary values)
- ✓ Minimal values

## Implementation Details

The solution uses a straightforward approach:
1. Calculate volume from dimensions
2. Check if package is bulky (volume or dimension criteria)
3. Check if package is heavy (mass criteria)
4. Return appropriate stack based on the combination