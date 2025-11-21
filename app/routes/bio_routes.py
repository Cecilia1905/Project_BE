# app/routes/bio_routes.py
from flask import Blueprint, jsonify, request, abort
from app.models.bio_model import Biofarmaka
from app.extensions import db

bio_bp = Blueprint("bio_bp", __name__, url_prefix="/biofarmaka")

@bio_bp.route("/", methods=["GET"])
def get_all_bio():
    q = Biofarmaka.query
    prov = request.args.get("provinsi")
    tahun = request.args.get("tahun")
    if prov:
        q = q.filter(Biofarmaka.Provinsi.ilike(f"%{prov}%"))
    if tahun:
        q = q.filter(Biofarmaka.Tahun == str(tahun))
    limit = min(1000, int(request.args.get("limit", 100)))
    offset = max(0, int(request.args.get("offset", 0)))
    rows = q.offset(offset).limit(limit).all()
    return jsonify([r.to_dict() for r in rows]), 200

@bio_bp.route("/<int:bio_id>", methods=["GET"])
def get_bio(bio_id):
    bio = Biofarmaka.query.get_or_404(bio_id)
    return jsonify(bio.to_dict()), 200

@bio_bp.route("/<int:bio_id>", methods=["PUT"])
def update_bio(bio_id):
    bio = Biofarmaka.query.get_or_404(bio_id)
    data = request.get_json() or {}
    # update only provided fields
    bio.Provinsi = data.get("Provinsi", bio.Provinsi)
    bio.Jahe = data.get("Jahe", bio.Jahe)
    bio.Laos = data.get("Laos/Lengkuas", bio.Laos) or data.get("Laos", bio.Laos)
    bio.Kencur = data.get("Kencur", bio.Kencur)
    bio.Kunyit = data.get("Kunyit", bio.Kunyit)
    bio.Lempuyang = data.get("Lempuyang", bio.Lempuyang)
    bio.Temulawak = data.get("Temulawak", bio.Temulawak)
    bio.Temuireng = data.get("Temuireng", bio.Temuireng)
    bio.Tahun = data.get("Tahun", bio.Tahun)

    db.session.commit()
    return jsonify({"message": "Updated successfully", "data": bio.to_dict()}), 200

@bio_bp.route("/<int:bio_id>", methods=["DELETE"])
def delete_bio(bio_id):
    bio = Biofarmaka.query.get_or_404(bio_id)
    db.session.delete(bio)
    db.session.commit()
    return jsonify({"message": "Deleted successfully"}), 200

@bio_bp.route("/", methods=["POST"])
def create_bio():
    """
    Create a new Biofarmaka record.
    Expects JSON body. Minimal fields: Provinsi (required).
    """
    data = request.get_json() or {}
    # minimal validation
    if not data.get("Provinsi"):
        return jsonify({"error": "Field 'Provinsi' required"}), 400

    # map incoming names to model fields — sesuaikan nama modelmu
    b = Biofarmaka(
        Provinsi = data.get("Provinsi"),
        Jahe = data.get("Jahe") or data.get("Jahe (Kg)"),
        Laos = data.get("Laos") or data.get("Laos/Lengkuas"),
        Kencur = data.get("Kencur"),
        Kunyit = data.get("Kunyit"),
        Lempuyang = data.get("Lempuyang"),
        Temulawak = data.get("Temulawak"),
        Temuireng = data.get("Temuireng"),
        Tahun = data.get("Tahun")
    )

    db.session.add(b)
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "DB error", "detail": str(e)}), 500

    return jsonify({"message": "created", "id": b.id}), 201

