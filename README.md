---
title: CISC 121 Final Project
emoji: 💻
colorFrom: blue
colorTo: pink
sdk: gradio
sdk_version: 6.0.2
app_file: app.py
pinned: false
license: mit
---

# AI Usage:
All of the prompts performed to create the app and README are included in the video titled "Used AI Prompts - CISC-121 Final Project Luke Cornell-Conboy" found in the same drive folder as the Testing and Verification.
Sections written by AI are marked starting with a # * and ending with a # ^

# Testing and Verification:
https://drive.google.com/drive/folders/1O7NyUIZfhdNDC7QzTQi9GAEAEc2CtLhK?usp=drive_link

\# *

# Binary Search Visualizer

An interactive visualization tool for understanding the binary search algorithm through animated step-by-step execution.

## Four Pillars of Computational Thinking

### Decomposition: What smaller steps form your chosen algorithm?

The binary search algorithm is decomposed into the following smaller steps:

1. **Input Parsing** - Convert user input string into a sorted array of integers
2. **Range Initialization** - Set left pointer to index 0 and right pointer to last index
3. **Middle Calculation** - Calculate mid-point index: `mid = (left + right) // 2`
4. **Value Comparison** - Compare target value with element at mid index
5. **Range Adjustment** - Based on comparison:
   - If target equals mid value: element found (success)
   - If target is greater: move left pointer to `mid + 1` (search right half)
   - If target is less: move right pointer to `mid - 1` (search left half)
6. **Loop Continuation** - Repeat steps 3-5 until target is found or `left > right`
7. **Result Display** - Show final outcome (found or not found)

Each step is visualized separately in the animation, allowing users to see how the search space is progressively narrowed.

### Pattern Recognition: How does it repeatedly reach, compare, or swap values?

Binary search exhibits the following repeated patterns:

1. **Divide and Conquer Pattern** - The algorithm repeatedly divides the search space in half:
   - Calculate the middle index
   - Determine which half contains the target
   - Discard the irrelevant half

2. **Comparison Pattern** - At each iteration, the same three-way comparison is performed:
   - `array[mid] == target` → Success
   - `array[mid] < target` → Search right
   - `array[mid] > target` → Search left

3. **Range Narrowing Pattern** - The search range consistently shrinks:
   - Active range highlighted in yellow shows decreasing size
   - Left and right boundaries converge toward the target
   - Maximum iterations: log₂(n) where n is array size

4. **No Swapping** - Unlike sorting algorithms, binary search is a read-only operation that only compares values without modifying the array structure

### Abstraction: Which details of the process should be shown to the user and how to show it, and which details should be discarded (i.e., not shown)?

**Details Shown to the User:**

1. **Visual Array Representation**
   - Small arrays (≤100): Individual boxes with numbers
   - Large arrays (>100): Bar chart with height representing values
   
2. **Search State Indicators** (color-coded highlighting):
   - **Blue** - Current mid-point being examined
   - **Yellow** - Active search range (left to right pointers)
   - **Green** - Target found at this index
   - **Gray** - Elements outside current search range

3. **Step-by-Step Messages**
   - "Checking middle index X: value = Y"
   - "Value < target, searching right half"
   - "Value > target, searching left half"
   - "✓ Found target at index X" or "✗ Target not found"

4. **User Controls**
   - Animation speed slider (0.3-2.0 seconds per step)
   - Array generator with customizable range and size
   - Option for unique values or allowing duplicates

**Details Discarded (Not Shown):**

1. **Internal Implementation Details**
   - Pointer variable names (`left`, `right`, `mid`)
   - Specific arithmetic operations for mid calculation
   - Memory addresses or array storage details
   
2. **Function Call Stack** - No display of recursive or iterative function mechanics

3. **Validation Logic** - Input validation errors are shown, but the underlying parsing/validation code is hidden

4. **HTML/CSS Rendering** - Visual representation is seamless; users don't see SVG coordinates, percentage calculations, or styling code

5. **Time Complexity Calculations** - While inherently O(log n), exact operation counts are not displayed

### Algorithm Design: How will input → processing → output flow to and from the user? Including the use of the graphical user interface (GUI).

**Input Flow:**

1. **Tab 1: Binary Search**
   - User enters a sorted array (comma or space-separated)
   - User enters target value to search for
   - User adjusts animation speed slider
   - User clicks "Start Binary Search Animation" button

2. **Tab 2: Generate Array**
   - User enters lower limit, upper limit, and array size
   - User toggles "Allow Duplicates" checkbox
   - User clicks "Generate Sorted Array" button
   - User clicks "Use This Array in Search" to auto-transfer to Tab 1

**Processing Flow:**

1. **Input Validation**
   - Parse array string into list of integers
   - Verify target is a valid integer
   - Check if array is sorted (required for binary search)

2. **Binary Search Execution**
   - Initialize left and right pointers
   - Enter animation loop:
     - Calculate mid index
     - Generate visualization frame with current state
     - Yield frame to UI (creates animation effect)
     - Apply time delay based on speed setting
     - Compare and adjust pointers
   - Continue until target found or search space exhausted

3. **Array Generation Processing**
   - Validate range and size inputs
   - Generate random sorted array:
     - With duplicates: use `random.randint()` repeatedly
     - Without duplicates: use `random.sample()` for uniqueness
   - Format as comma-separated string

**Output Flow:**

1. **Visual Display**
   - HTML rendering in the "Binary Search Animation" section
   - Dynamic updates as generator yields new frames
   - Color-coded boxes or bars showing search progress

2. **Status Messages**
   - Real-time feedback above visualization
   - Clear indication of current algorithm step
   - Success/failure message at completion

3. **Generated Array Output**
   - Formatted array string in "Generated Array" textbox
   - Ready for manual copy or automatic transfer via button

**GUI Architecture (Gradio):**

- **Tab-based Interface** - Separates search functionality from array generation
- **Reactive Components** - Button clicks trigger function calls with automatic input/output binding
- **Generator Pattern** - `yield` statements enable streaming animation updates
- **Cross-tab Communication** - "Use This Array" button transfers data between tabs
- **Responsive Design** - Bar charts scale to full screen width for large datasets

\# ^