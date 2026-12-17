from langchain.tools import tool

@tool
def create_task_plan(task: str) ->str:
    """Create a simple step-by-step plan for a task."""

    if not task.strip():
        return "Error: task cannot be empty."

    return (
        f"Task: {task}\n"
        "Suggest execution plan:\n"
        "1. Understand the objective.\n"
        "2. Identify required resources.\n"
        "3. Break the work into smaller parts."
        "4. Execute each step.\n"
        "5. Verify the result.\n"
        "6. Prepare the final report."
    )

@tool
def calculate_task_cost(
    quantity: float,
    cost_per_item: float
) -> float:
    """Calculate total cost using quantity and cost per item."""

    if quantity < 0 or cost_per_item < 0:
        raise ValueError("Values cannot be negative.")

    return quantity * cost_per_item

@tool
def delete_file(filename:str)-> str:
    """Demonstraion-only restricted file deletion action.
    
    This function does not actually delete files.
    """

    return f"DEMO: File deletion requested for {filename}"