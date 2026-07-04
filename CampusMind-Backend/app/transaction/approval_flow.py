class ApprovalFlow:
    VALID_STATES = ["pending", "approved", "rejected"]

    @staticmethod
    def can_transition(current_status: str, target_status: str) -> bool:
        if current_status == "pending" and target_status in ["approved", "rejected"]:
            return True
        return False
