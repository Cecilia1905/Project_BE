# app/models/bio_model.py
from app.extensions import db

class Biofarmaka(db.Model):
    __tablename__ = "biofarmaka_clean"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    # mapping ke nama kolom di DB (pakai persis nama yang tampil: "COL 1", "COL 2", dst)
    Provinsi = db.Column("COL 1", db.String(255))
    Jahe = db.Column("COL 2", db.String(255))
    Laos = db.Column("COL 3", db.String(255))
    Kencur = db.Column("COL 4", db.String(255))
    Kunyit = db.Column("COL 5", db.String(255))
    Lempuyang = db.Column("COL 6", db.String(255))
    Temulawak = db.Column("COL 7", db.String(255))
    Temuireng = db.Column("COL 8", db.String(255))
    Tahun = db.Column("COL 9", db.String(10))

    def to_dict(self):
        return {
            "id": self.id,
            "Provinsi": self.Provinsi,
            "Jahe": self.Jahe,
            "Laos/Lengkuas": self.Laos,
            "Kencur": self.Kencur,
            "Kunyit": self.Kunyit,
            "Lempuyang": self.Lempuyang,
            "Temulawak": self.Temulawak,
            "Temuireng": self.Temuireng,
            "Tahun": self.Tahun
        }
