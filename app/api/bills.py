from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.schemas.bill_schema import (
    BillCreate,
    BillUpdate,
    BillStatusUpdate,
    BillListResponse,
    SingleBillResponse,
    DeleteBillResponse
)

from app.services.bill_service import (
    create_bill,
    get_all_bills,
    get_bill_by_id,
    update_bill,
    delete_bill,
    update_bill_status
)

router = APIRouter(
    tags=["Bills"]
)


# ==========================================================
# CREATE BILL
# ==========================================================

@router.post(
    "/bills",
    response_model=SingleBillResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_bill(
    bill_data: BillCreate,
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):

    firebase_uid = user_data["uid"]

    bill = create_bill(
        db=db,
        bill_data=bill_data,
        firebase_uid=firebase_uid
    )

    return {
        "success": True,
        "message": "Bill created successfully.",
        "data": bill
    }


# ==========================================================
# GET ALL BILLS
# ==========================================================

@router.get(
    "/bills",
    response_model=BillListResponse
)
def get_bills(
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):

    firebase_uid = user_data["uid"]

    bills = get_all_bills(
        db=db,
        firebase_uid=firebase_uid
    )

    return {
        "success": True,
        "message": "Bills fetched successfully.",
        "data": bills
    }


# ==========================================================
# GET SINGLE BILL
# ==========================================================

@router.get(
    "/bills/{bill_id}",
    response_model=SingleBillResponse
)
def get_single_bill(
    bill_id: int,
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):

    firebase_uid = user_data["uid"]

    bill = get_bill_by_id(
        db=db,
        bill_id=bill_id,
        firebase_uid=firebase_uid
    )

    if not bill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bill not found."
        )

    return {
        "success": True,
        "message": "Bill fetched successfully.",
        "data": bill
    }


# ==========================================================
# UPDATE BILL
# ==========================================================

@router.put(
    "/bills/{bill_id}",
    response_model=SingleBillResponse
)
def update_existing_bill(
    bill_id: int,
    bill_data: BillUpdate,
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):

    firebase_uid = user_data["uid"]

    bill = get_bill_by_id(
        db=db,
        bill_id=bill_id,
        firebase_uid=firebase_uid
    )

    if not bill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bill not found."
        )

    updated_bill = update_bill(
        db=db,
        bill=bill,
        bill_data=bill_data
    )

    return {
        "success": True,
        "message": "Bill updated successfully.",
        "data": updated_bill
    }


# ==========================================================
# UPDATE BILL STATUS
# ==========================================================

@router.patch(
    "/bills/{bill_id}/status",
    response_model=SingleBillResponse
)
def change_bill_status(
    bill_id: int,
    status_data: BillStatusUpdate,
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):

    firebase_uid = user_data["uid"]

    bill = get_bill_by_id(
        db=db,
        bill_id=bill_id,
        firebase_uid=firebase_uid
    )

    if not bill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bill not found."
        )

    updated_bill = update_bill_status(
        db=db,
        bill=bill,
        status=status_data.status
    )

    return {
        "success": True,
        "message": "Bill status updated successfully.",
        "data": updated_bill
    }


# ==========================================================
# DELETE BILL
# ==========================================================

@router.delete(
    "/bills/{bill_id}",
    response_model=DeleteBillResponse
)
def remove_bill(
    bill_id: int,
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):

    firebase_uid = user_data["uid"]

    bill = get_bill_by_id(
        db=db,
        bill_id=bill_id,
        firebase_uid=firebase_uid
    )

    if not bill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bill not found."
        )

    delete_bill(
        db=db,
        bill=bill
    )

    return {
        "success": True,
        "message": "Bill deleted successfully."
    }