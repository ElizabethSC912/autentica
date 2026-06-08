from flask import Flask
from flask_migrate import Migrate
from app.extensions import db, bcrypt, login_manager
from app.models import User

migrate = Migrate()

def create_app():
    app = Flask(__name__)

    app.config.from_object("app.config.Config")

    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)

    migrate.init_app(app, db)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Autenticación
    from app.auth import auth_bp
    from app.main import main_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)

    # Trabajo en equipo
    from blueprintapp.core.routes import bp_core
    from blueprintapp.miembros.routes import bp_miembro
    from blueprintapp.tareas.routes import bp_tarea

    app.register_blueprint(bp_core, url_prefix="/")
    app.register_blueprint(bp_miembro, url_prefix="/miembros")
    app.register_blueprint(bp_tarea, url_prefix="/tareas")

    with app.app_context():
        db.create_all()

    return app