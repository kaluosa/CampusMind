from database.db_session import SessionLocal


class DBTool:
    def create_record(self, model_class, data: dict):
        with SessionLocal() as db:
            record = model_class(**data)
            db.add(record)
            db.commit()
            db.refresh(record)
            return record

    def update_record(self, model_class, record_id: int, data: dict):
        with SessionLocal() as db:
            record = db.query(model_class).filter(model_class.id == record_id).first()
            if not record:
                return None
            for key, value in data.items():
                setattr(record, key, value)
            db.commit()
            db.refresh(record)
            return record
