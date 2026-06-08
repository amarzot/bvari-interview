CREATE TABLE details (
    id INTEGER PRIMARY KEY AUTOINCREMENT
    , patient_id TEXT NOT NULL UNIQUE
    , first_name TEXT NOT NULL
    , last_name TEXT NOT NULL
    , gender TEXT NOT NULL
    , street_address TEXT NOT NULL
    , city TEXT NOT NULL
    , state TEXT NOT NULL
    , zip_code TEXT NOT NULL
    , phone TEXT NOT NULL
);

CREATE TABLE diagnosis (
  id INTEGER PRIMARY KEY AUTOINCREMENT
  , patient_id INTEGER NOT NULL REFERENCES patient (patient_id)
  , diagnosis TEXT NOT NULL
);

CREATE TABLE gene (
  id INTEGER PRIMARY KEY AUTOINCREMENT
  , patient_id INTEGER NOT NULL REFERENCES patient (patient_id)
  , gene TEXT NOT NULL
);
