from flask import Flask
from flask_cors import CORS
from .config import Config
from .extensions import db, jwt
from .routes import api
from .auth import auth_bp
from werkzeug.security import generate_password_hash
from .models import User, Club, club_members


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    CORS(app, resources={"/api/*": {"origins": app.config["FRONTEND_ORIGIN"]}})

    db.init_app(app)
    jwt.init_app(app)

    # Importing .models above registers every table with SQLAlchemy metadata.
    app.register_blueprint(api, url_prefix="/api")
    app.register_blueprint(auth_bp, url_prefix="/api/auth")

    @app.cli.command("init-db")
    def init_db():
        # Flask CLI commands automatically run inside an application context.
        db.create_all()

        if User.query.count() == 0:
            leader = User(
                name="Demo Leader",
                email="leader@example.com",
                password_hash=generate_password_hash("leader123"),
                is_leader=True,
            )
            member = User(
                name="Demo Member",
                email="member@example.com",
                password_hash=generate_password_hash("member123"),
                is_leader=False,
            )
            db.session.add(leader)
            db.session.add(member)
            db.session.flush()  # assigns leader.id without ending the transaction

            club = Club(name="Robotics", description="Builds robots", leader_id=leader.id)
            club.members.append(leader)
            club.members.append(member)
            db.session.add(club)
            db.session.commit()
            print("Created demo leader, member, and Robotics club")

        print("Database ready")

    return app
