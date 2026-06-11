.import --csv --skip 1 ./api/data/fake_patient_details.csv patient
.import --csv --skip 1 ./api/data/fake_patient_genes.csv tempgene
INSERT INTO gene (patient_id, gene) SELECT * from tempgene;
DROP TABLE tempgene;
.import --csv --skip 1 ./api/data/fake_patient_diagnosis.csv tempdiag
INSERT INTO diagnosis (patient_id, diagnosis) SELECT * from tempdiag;
DROP TABLE tempdiag;
