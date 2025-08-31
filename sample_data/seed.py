import os
import json
from sqlalchemy.orm import Session
from backend.app.db.session import get_engine
from backend.app.db.models import Property, Unit, Tenant, Lease, Payment
from backend.app.services.normalization import normalize_event

SAMPLE_EVENTS_PATH = os.path.join(os.path.dirname(__file__), "sample_rent_events.json")

def main():
    engine = get_engine()
    with Session(engine) as session:
        # Add a sample property and unit if not exists
        property_ = session.query(Property).filter_by(id="P1").first()
        if not property_:
            property_ = Property(id="P1", name="Main Street Apartments", address="123 Main St")
            session.add(property_)
        unit = session.query(Unit).filter_by(property_id="P1", number="101").first()
        if not unit:
            unit = Unit(property_id="P1", number="101", floor=1, bedrooms=2)
            session.add(unit)
        session.commit()

        # Load and normalize events
        with open(SAMPLE_EVENTS_PATH, "r") as f:
            events = json.load(f)
        for event in events:
            normalize_event(event, session)
        session.commit()
    print("Seeded sample data.")

if __name__ == "__main__":
    main()
