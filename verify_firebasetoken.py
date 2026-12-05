from fastapi import Header

def verify_firebase_token(
    authorization: str = Header(None)
):

    print("========== AUTH HEADER ==========")
    print(authorization)
    print("================================")

    if authorization is None:

        raise HTTPException(
            status_code=401,
            detail="Authorization header missing"
        )

    ...