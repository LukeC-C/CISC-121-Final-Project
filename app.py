# *

# Import required libraries
import gradio as gr  # For creating the web-based GUI
import time  # For controlling animation speed delays

def parse_array(input_text):
    """
    Parse user input string into a list of integers.
    Accepts various formats: "1,2,3" or "1 2 3" or "[1,2,3]"
    
    Args:
        input_text (str): The user's input string containing numbers
        
    Returns:
        list: A list of integers, or None if parsing fails
    """
    try:
        # Remove any square brackets from input (allows [1,2,3] format)
        cleaned = input_text.strip().replace('[', '').replace(']', '')
        
        # Replace commas with spaces, then split on whitespace
        # Filter out empty strings and convert each element to integer
        numbers = [int(x.strip()) for x in cleaned.replace(',', ' ').split() if x.strip()]
        
        return numbers
    except ValueError:
        # Return None if any value cannot be converted to integer
        return None

def create_bar_chart_display(numbers, target_idx=None, mid_idx=None, highlight_range=None, message=""):
    """
    Generate HTML bar chart visualization for large arrays (>100 elements).
    Uses SVG to render bars with color-coded highlighting for search states.
    
    Args:
        numbers (list): The sorted array of integers to visualize
        target_idx (int, optional): Index of found target (highlighted green)
        mid_idx (int, optional): Current middle index being checked (highlighted blue)
        highlight_range (tuple, optional): (left, right) indices for active search range (highlighted yellow)
        message (str, optional): Status message to display above chart
        
    Returns:
        str: HTML string containing the SVG bar chart
    """
    if not numbers:
        return "<p style='color: red;'>Invalid input.</p>"
    
    # Calculate chart dimensions and scaling parameters
    chart_width = "100%"  # Responsive full width
    chart_height = 500  # Fixed height in pixels
    bar_width_percent = 100 / len(numbers)  # Each bar's width as percentage
    
    # Determine value range for normalizing bar heights
    min_val = min(numbers)
    max_val = max(numbers)
    value_range = max_val - min_val if max_val != min_val else 1  # Avoid division by zero
    mid_val = (min_val + max_val) / 2  # Middle value for Y-axis label
    
    # Build HTML structure for the chart
    html = f"<div style='margin-bottom: 10px; font-size: 18px; font-weight: bold;'>{message}</div>"
    html += f"<div style='display: flex; margin: 20px 0; width: 100%;'>"
    
    # Create Y-axis with three labels (max, middle, min values)
    html += f"""
    <div style='display: flex; flex-direction: column; justify-content: space-between; height: {chart_height}px; margin-right: 10px; font-size: 14px; min-width: 50px;'>
        <div>{max_val}</div>
        <div>{int(mid_val)}</div>
        <div>{min_val}</div>
    </div>
    """
    
    # Create SVG container for bars (viewBox enables responsive scaling)
    html += f"<svg width='100%' height='{chart_height}' viewBox='0 0 100 {chart_height}' preserveAspectRatio='none' style='border: 1px solid #ccc; flex-grow: 1;'>"
    
    # Draw each bar in the array
    for i, num in enumerate(numbers):
        # Normalize bar height to fit within chart height
        normalized_height = ((num - min_val) / value_range) * chart_height
        y_position = chart_height - normalized_height  # SVG coordinates start from top
        
        # Determine bar color based on current search state
        bar_color = "#cccccc"  # Default: gray (not in active search)
        
        if target_idx is not None and i == target_idx:
            # Target found at this index
            bar_color = "#4CAF50"  # Green
        elif mid_idx is not None and i == mid_idx:
            # Currently examining this middle index
            bar_color = "#2196F3"  # Blue
        elif highlight_range is not None and highlight_range[0] <= i <= highlight_range[1]:
            # Within active search range
            bar_color = "#FFEB3B"  # Yellow
        
        # Create SVG rectangle for this bar
        x_position = i * bar_width_percent
        html += f"<rect x='{x_position}%' y='{y_position}' width='{bar_width_percent}%' height='{normalized_height}' fill='{bar_color}' stroke='none'/>"
    
    # Close SVG and container div
    html += "</svg></div>"
    return html

def create_array_display_with_highlights(numbers, target_idx=None, mid_idx=None, highlight_range=None, message=""):
    """
    Generate HTML visualization for the array with color-coded highlighting.
    Automatically chooses between box display (≤100 elements) or bar chart (>100 elements).
    
    Args:
        numbers (list): The sorted array of integers to visualize
        target_idx (int, optional): Index of found target (highlighted green)
        mid_idx (int, optional): Current middle index being checked (highlighted blue)
        highlight_range (tuple, optional): (left, right) indices for active search range (highlighted yellow)
        message (str, optional): Status message to display above visualization
        
    Returns:
        str: HTML string containing the visualization
    """
    if not numbers:
        return "<p style='color: red;'>Invalid input. Please enter numbers separated by spaces or commas.</p>"
    
    # Use bar chart for large arrays (better performance and readability)
    if len(numbers) > 100:
        return create_bar_chart_display(numbers, target_idx, mid_idx, highlight_range, message)
    
    # For small arrays (≤100), use box display with individual number values
    html = f"<div style='margin-bottom: 10px; font-size: 18px; font-weight: bold;'>{message}</div>"
    html += "<div style='display: flex; flex-wrap: wrap; gap: 10px; justify-content: center; margin: 20px 0;'>"
    
    for i, num in enumerate(numbers):
        # Determine box styling based on current search state
        background_color = "#f0f0f0"  # Default: light gray
        border_color = "#333"  # Default: dark gray border
        
        if target_idx is not None and i == target_idx:
            # Target found at this index
            background_color = "#4CAF50"  # Green
            border_color = "#2E7D32"  # Dark green
        elif mid_idx is not None and i == mid_idx:
            # Currently examining this middle index
            background_color = "#2196F3"  # Blue
            border_color = "#1565C0"  # Dark blue
        elif highlight_range is not None and highlight_range[0] <= i <= highlight_range[1]:
            # Within active search range
            background_color = "#FFEB3B"  # Yellow
            border_color = "#F9A825"  # Dark yellow
        
        # Create styled box for this number
        html += f"""
        <div style='
            border: 2px solid {border_color};
            padding: 15px 20px;
            background-color: {background_color};
            border-radius: 5px;
            font-size: 20px;
            font-weight: bold;
            min-width: 60px;
            text-align: center;
            color: #000000;
        '>
            {num}
        </div>
        """
    
    # Close container div
    html += "</div>"
    return html

def binary_search_animate(numbers, target, speed=1.0):
    """
    Generator function that performs binary search and yields each step as an animation frame.
    Implements the classic binary search algorithm with visual feedback at each iteration.
    
    Args:
        numbers (list): Sorted array of integers to search
        target (int): Value to search for
        speed (float): Animation delay in seconds (not used here, handled by caller)
        
    Yields:
        str: HTML visualization for each step of the search
    """
    # Initialize search boundaries
    left = 0  # Left pointer starts at beginning
    right = len(numbers) - 1  # Right pointer starts at end
    
    # Show initial state of the array
    yield create_array_display_with_highlights(
        numbers, 
        message=f"Starting binary search for target: {target}"
    )
    
    # Continue searching while the search space is valid
    while left <= right:
        # Calculate middle index (integer division)
        mid = (left + right) // 2
        
        # Display current state: examining middle element
        yield create_array_display_with_highlights(
            numbers,
            mid_idx=mid,
            highlight_range=(left, right),
            message=f"Checking middle index {mid}: value = {numbers[mid]}"
        )
        
        # Case 1: Target found at middle index
        if numbers[mid] == target:
            yield create_array_display_with_highlights(
                numbers,
                target_idx=mid,
                message=f"✓ Found target {target} at index {mid}!"
            )
            return  # Exit the generator - search complete
        
        # Case 2: Target is greater than middle value - search right half
        elif numbers[mid] < target:
            # Show which half will be searched next
            yield create_array_display_with_highlights(
                numbers,
                mid_idx=mid,
                highlight_range=(mid + 1, right),
                message=f"{numbers[mid]} < {target}, searching right half"
            )
            left = mid + 1  # Move left boundary right
        
        # Case 3: Target is less than middle value - search left half
        else:
            # Show which half will be searched next
            yield create_array_display_with_highlights(
                numbers,
                mid_idx=mid,
                highlight_range=(left, mid - 1),
                message=f"{numbers[mid]} > {target}, searching left half"
            )
            right = mid - 1  # Move right boundary left
    
    # If we exit the loop, target was not found
    yield create_array_display_with_highlights(
        numbers,
        message=f"✗ Target {target} not found in array"
    )

def generate_sorted_array(lower_limit, upper_limit, array_size, allow_duplicates):
    """
    Generate a sorted array of random integers within the specified range.
    Can generate arrays with or without duplicate values based on user preference.
    
    Args:
        lower_limit (str): Minimum value in the range
        upper_limit (str): Maximum value in the range
        array_size (str): Number of elements to generate
        allow_duplicates (bool): Whether to allow duplicate values
        
    Returns:
        str: Comma-separated string of sorted integers, or error message
    """
    import random
    
    # Validate and convert input strings to integers
    try:
        lower = int(lower_limit)
        upper = int(upper_limit)
        size = int(array_size)
    except ValueError:
        return "Error: Please enter valid integer values"
    
    # Validate range constraints
    if lower >= upper:
        return "Error: Lower limit must be less than upper limit"
    
    if size <= 0:
        return "Error: Array size must be greater than 0"
    
    if size > 10000:
        return "Error: Array size cannot exceed 10000"
    
    # Generate array based on duplicate preference
    if allow_duplicates:
        # Allow duplicates: use randint which can repeat values
        array = sorted([random.randint(lower, upper) for _ in range(size)])
    else:
        # No duplicates: check if enough unique values exist
        available_range = upper - lower + 1
        if size > available_range:
            return f"Error: Cannot generate {size} unique values in range [{lower}, {upper}]. Maximum unique values: {available_range}"
        
        # Generate unique random integers using random.sample
        array = sorted(random.sample(range(lower, upper + 1), size))
    
    # Convert array to comma-separated string for display
    return ", ".join(map(str, array))

def perform_binary_search(array_input, target_input, speed):
    """
    Main controller function that validates inputs and orchestrates the binary search animation.
    This is a generator function that yields HTML frames for the Gradio interface.
    
    Args:
        array_input (str): User's input string containing the array
        target_input (str): User's input string containing the target value
        speed (float): Seconds to pause between animation frames
        
    Yields:
        str: HTML visualization for each step of the search, or error messages
    """
    # Parse the input string into a list of integers
    numbers = parse_array(array_input)
    
    if numbers is None:
        yield "<p style='color: red;'>Invalid array input. Please enter numbers separated by spaces or commas.</p>"
        return
    
    # Parse and validate target value
    try:
        target = int(target_input)
    except ValueError:
        yield "<p style='color: red;'>Invalid target value. Please enter a valid integer.</p>"
        return
    
    # Verify array is sorted (required for binary search correctness)
    if numbers != sorted(numbers):
        yield "<p style='color: red;'>Warning: Array must be sorted for binary search to work correctly!</p>"
        return
    
    # Execute binary search with animation
    for frame in binary_search_animate(numbers, target, speed):
        yield frame  # Send frame to UI
        time.sleep(speed)  # Pause between frames for animation effect

# ============================================================================
# GRADIO USER INTERFACE DEFINITION
# ============================================================================

# Create the main Gradio interface with tabbed layout
with gr.Blocks() as binary_search_ui:
    gr.Markdown("# Binary Search Visualizer")
    
    with gr.Tabs():
        # ====================================================================
        # TAB 1: BINARY SEARCH VISUALIZATION
        # ====================================================================
        with gr.Tab("Binary Search"):
            gr.Markdown("Enter a **sorted** array of numbers and a target value to search for")
            
            # Input fields arranged horizontally
            with gr.Row():
                # Array input field
                array_input = gr.Textbox(
                    label="Enter Sorted Array",
                    placeholder="Example: 1, 3, 5, 7, 9, 11, 13, 15, 17, 19",
                    lines=1
                )
                
                # Target value input field
                target_input = gr.Textbox(
                    label="Enter Target Value",
                    placeholder="Example: 13",
                    lines=1
                )
            
            # Animation speed control slider
            speed_slider = gr.Slider(
                minimum=0.3,
                maximum=2.0,
                value=0.8,
                step=0.1,
                label="Animation Speed (seconds per step)",
                info="Lower = faster, Higher = slower"
            )
            
            # Button to trigger the search animation
            search_btn = gr.Button("Start Binary Search Animation", variant="primary")
            
            # Output area where animation frames are displayed
            search_visualization = gr.HTML(label="Binary Search Animation")
            
            # Wire up the button click event to the search function
            search_btn.click(
                fn=perform_binary_search,
                inputs=[array_input, target_input, speed_slider],
                outputs=search_visualization
            )
        
        # ====================================================================
        # TAB 2: ARRAY GENERATOR
        # ====================================================================
        with gr.Tab("Generate Array"):
            gr.Markdown("### Generate a Random Sorted Array")
            gr.Markdown("Enter the range of values and size for your array")
            
            # Input fields arranged horizontally
            with gr.Row():
                # Lower bound of value range
                lower_text = gr.Textbox(
                    label="Lower Limit",
                    placeholder="1",
                    value="1"
                )
                
                # Upper bound of value range
                upper_text = gr.Textbox(
                    label="Upper Limit",
                    placeholder="100",
                    value="100"
                )
                
                # Number of elements to generate
                size_text = gr.Textbox(
                    label="Array Size",
                    placeholder="10",
                    value="10"
                )
            
            # Option to allow or prevent duplicate values
            duplicates_checkbox = gr.Checkbox(
                label="Allow Duplicates",
                value=False,
                info="Check to allow duplicate values in the array"
            )
            
            # Action buttons arranged horizontally
            with gr.Row():
                # Generate the array based on specified parameters
                generate_btn = gr.Button("Generate Sorted Array", variant="primary")
                
                # Automatically transfer generated array to the Binary Search tab
                use_array_btn = gr.Button("Use This Array in Search", variant="secondary")
            
            # Display area for the generated array
            generated_array = gr.Textbox(
                label="Generated Array",
                placeholder="Generated array will appear here",
                lines=2
            )
            
            # Wire up generate button to array generation function
            generate_btn.click(
                fn=generate_sorted_array,
                inputs=[lower_text, upper_text, size_text, duplicates_checkbox],
                outputs=generated_array
            )
            
            # Helper function to transfer array between tabs
            def transfer_array_to_search(gen_array):
                """Copy generated array to the search input field"""
                return gen_array
            
            # Wire up transfer button to move array to Binary Search tab
            use_array_btn.click(
                fn=transfer_array_to_search,
                inputs=generated_array,
                outputs=array_input
            )

# ============================================================================
# APPLICATION ENTRY POINT
# ============================================================================

# Launch the Gradio web interface
if __name__ == "__main__":
    binary_search_ui.launch()

# ^