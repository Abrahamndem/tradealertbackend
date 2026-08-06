from database import Base, engine, init_db
import models

print("Dropping all tables...")
Base.metadata.drop_all(bind=engine)
print("Creating all tables...")
init_db()
print("Done!")
