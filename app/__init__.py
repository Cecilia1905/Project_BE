# app/__init__.py
from flask import Flask
from app.extensions import db, migrate
from app.config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Inisialisasi database dan migrasi (migrate bisa di-comment jika belum perlu)
    db.init_app(app)
    try:
        migrate.init_app(app, db)
    except Exception:
        # jika migrate belum diinginkan, jangan crash; hanya log/abaikan sementara
        pass

    # Register blueprints di dalam create_app untuk menghindari circular imports
    # Pastikan file app/routes/bio_routes.py dan app/routes/user_routes.py ada
    from app.routes.user_routes import user_bp
    app.register_blueprint(user_bp, url_prefix='/api/users')

    # if you have bio_routes, register it too
    try:
        from app.routes.bio_routes import bio_bp
        app.register_blueprint(bio_bp, url_prefix='/biofarmaka')
    except Exception:
        # kalau belum ada file bio_routes, jangan crash; kita bisa tambahkan nanti
        pass

    return app

# buat instance modul agar "from app import app" bekerja di skrip yang lain
app = create_app()
