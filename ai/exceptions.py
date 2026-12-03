class AIServiceError(Exception):
    pass

class ToolExecutionError(Exception):
    """Raised when a tool request is rejected."""
    pass