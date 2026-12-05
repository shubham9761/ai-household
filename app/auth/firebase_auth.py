from fastapi import HTTPException, Depends
from fastapi.security import HTTPAuthorizationCredentials
from fastapi.security import HTTPBearer

from firebase_admin import auth


security = HTTPBearer()


def verify_firebase_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    Verify a Firebase ID Token.

    A small clock-skew tolerance is allowed so minor differences between this
    machine's clock and Google's do not reject otherwise-valid tokens.

    NOTE (debug): the *real* rejection reason is returned in `detail` and
    printed to the server console. Before production, narrow `detail` back to a
    generic message so internal errors are not exposed to clients.
    """

    token = credentials.credentials

    try:
        # clock_skew_seconds requires firebase-admin >= 6.2; fall back if older.
        try:
            decoded_token = auth.verify_id_token(
                token,
                clock_skew_seconds=60,
            )
        except TypeError:
            decoded_token = auth.verify_id_token(token)

        return decoded_token

    except auth.ExpiredIdTokenError as exc:
        reason = f"Token expired: {exc}"

    except auth.RevokedIdTokenError as exc:
        reason = f"Token revoked: {exc}"

    except auth.CertificateFetchError as exc:
        # The server could not download Google's public signing keys.
        # Almost always a network / proxy / offline problem on the backend.
        reason = f"Could not fetch Google signing keys (network issue): {exc}"

    except auth.InvalidIdTokenError as exc:
        # Covers "used too early" (clock behind), bad signature, wrong aud, etc.
        reason = f"Invalid ID token: {exc}"

    except Exception as exc:  # noqa: BLE001
        reason = f"{type(exc).__name__}: {exc}"

    # Show the true reason in the uvicorn terminal so you can read it.
    print(f"[AUTH] Firebase token rejected -> {reason}")

    raise HTTPException(
        status_code=401,
        detail=reason,
    )