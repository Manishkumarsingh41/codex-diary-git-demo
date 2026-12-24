"""Session helpers for the demo login flow."""

import secrets


def create_session_token():
    return secrets.token_hex(16)
