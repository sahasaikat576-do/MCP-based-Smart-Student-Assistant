
from mcp.server.mcpserver import MCPServer
from math import ceil

# Create MCP server
mcp = MCPServer("Padho Student Assistant")

# TOOL 1: Smart Calculator
@mcp.tool()
def padho_add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b

@mcp.tool()
def padho_calculate(a: float, b: float, operation: str) -> str:
    """Perform addition, subtraction, multiplication or division."""

    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        if b == 0:
            return "Error: Division by zero is not allowed."
        result = a / b
    else:
        return "Invalid operation. Use add, subtract, multiply or divide."

    return f"Result: {result}"

# TOOL 2: Academic Performance Analyzer
@mcp.tool()
def padho_performance(obtained_marks: float, total_marks: float) -> str:
    """Calculate marks percentage and provide performance feedback."""

    if total_marks <= 0:
        return "Total marks must be greater than zero."

    if obtained_marks < 0 or obtained_marks > total_marks:
        return "Obtained marks must be between zero and total marks."

    percentage = (obtained_marks / total_marks) * 100

    if percentage >= 90:
        feedback = "Excellent performance!"
    elif percentage >= 75:
        feedback = "Very good performance. Keep improving!"
    elif percentage >= 60:
        feedback = "Good performance. More practice can help."
    elif percentage >= 40:
        feedback = "You passed this assessment. Focus on weak areas."
    else:
        feedback = "You need a focused improvement plan."

    return (
        f"Obtained marks: {obtained_marks}/{total_marks}\n"
        f"Percentage: {percentage:.2f}%\n"
        f"Feedback: {feedback}"
    )

# TOOL 3: Attendance Risk Analyzer
@mcp.tool()
def padho_attendance(
    attended_classes: int,
    total_classes: int,
    target_percentage: float = 75
) -> str:
    """Check attendance and calculate consecutive classes needed to reach a target."""

    if total_classes <= 0:
        return "Total classes must be greater than zero."

    if attended_classes < 0 or attended_classes > total_classes:
        return "Invalid attendance numbers."

    if not 0 < target_percentage <= 100:
        return "Target must be greater than 0 and at most 100."

    current = (attended_classes / total_classes) * 100

    if current >= target_percentage:
        return (
            f"Current attendance: {current:.2f}%\n"
            f"Status: Target achieved!\n"
            f"You are meeting your {target_percentage}% target."
        )

    if target_percentage == 100:
        return (
            f"Current attendance: {current:.2f}%\n"
            "A 100% target cannot be reached by attending "
            "future classes alone."
        )

    required = ceil(
        (target_percentage * total_classes - 100 * attended_classes)
        / (100 - target_percentage)
    )

    return (
        f"Current attendance: {current:.2f}%\n"
        f"Target: {target_percentage}%\n"
        f"Classes to attend consecutively: {required}\n"
        "Recommendation: Avoid missing upcoming classes."
    )

# TOOL 4: Study Session Planner
@mcp.tool()
def padho_study_plan(
    focus_minutes: int,
    sessions: int,
    break_minutes: int
) -> str:
    """Create a study schedule using focus sessions and breaks."""

    if focus_minutes <= 0 or sessions <= 0 or break_minutes < 0:
        return "Enter positive focus time and session count, and non-negative break time."

    total_focus = focus_minutes * sessions
    total_break = break_minutes * (sessions - 1)
    total_time = total_focus + total_break

    return (
        f"Study sessions: {sessions}\n"
        f"Focus time: {total_focus} minutes\n"
        f"Break time: {total_break} minutes\n"
        f"Total duration: {total_time} minutes\n"
        "Recommendation: Stay focused during each session."
    )

# Start MCP server
if __name__ == "__main__":
    mcp.run()