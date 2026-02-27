from functools import wraps
from flask_login import current_user
from flask import abort


def role_required(*roles):
    """
    Usage:
    @role_required("ADMIN")
    @role_required("ADMIN", "STAFF")
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(*args, **kwargs):
            if not current_user.is_authenticated:
                abort(401)

            if current_user.role not in roles:
                abort(403)

            return view_func(*args, **kwargs)
        return wrapper
    return decorator

