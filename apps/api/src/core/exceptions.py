"""Custom exception classes for the application."""

from typing import Any, Dict, Optional


class AppException(Exception):
    """Base exception for application errors."""

    def __init__(
        self,
        message: str,
        status_code: int = 500,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Initialize exception with message and optional details."""
        self.message = message
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class NotFoundError(AppException):
    """Resource not found error."""

    def __init__(
        self,
        resource: str,
        resource_id: Any,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Initialize not found error."""
        message = f"{resource} with id '{resource_id}' not found"
        super().__init__(message=message, status_code=404, details=details)


class ValidationError(AppException):
    """Validation error."""

    def __init__(
        self,
        message: str,
        field: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Initialize validation error."""
        error_details = details or {}
        if field:
            error_details["field"] = field
        super().__init__(message=message, status_code=422, details=error_details)


class ConflictError(AppException):
    """Resource conflict error."""

    def __init__(
        self,
        message: str,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Initialize conflict error."""
        super().__init__(message=message, status_code=409, details=details)


class AuthenticationError(AppException):
    """Authentication error."""

    def __init__(
        self,
        message: str = "Authentication required",
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Initialize authentication error."""
        super().__init__(message=message, status_code=401, details=details)


class AuthorizationError(AppException):
    """Authorization error."""

    def __init__(
        self,
        message: str = "Insufficient permissions",
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Initialize authorization error."""
        super().__init__(message=message, status_code=403, details=details)


class DatabaseError(AppException):
    """Database operation error."""

    def __init__(
        self,
        message: str = "Database operation failed",
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Initialize database error."""
        super().__init__(message=message, status_code=500, details=details)
