from flask import Blueprint, request, jsonify, session
from google.auth.transport import requests
from google.oauth2 import id_token
import os

auth_bp = Blueprint("auth", __name__)

# Google OAuth設定（実際の本番環境では環境変数から取得）
GOOGLE_CLIENT_ID = os.environ.get("GOOGLE_CLIENT_ID", "705350628264-l8i33q718d7u1hkevmg568iqm9p2agl4.apps.googleusercontent.com")

@auth_bp.route("/google-login", methods=["POST"])
def google_login():
    """Google IDトークンを検証してユーザーをログインさせる"""
    try:
        token = request.json.get("token")
        if not token:
            return jsonify({"error": "トークンが提供されていません"}), 400

        # Google IDトークンを検証
        idinfo = id_token.verify_oauth2_token(
            token, requests.Request(), GOOGLE_CLIENT_ID)

        # ユーザー情報を取得
        user_id = idinfo["sub"]
        email = idinfo["email"]
        name = idinfo["name"]
        picture = idinfo.get("picture", "")

        # セッションにユーザー情報を保存
        session["user"] = {
            "id": user_id,
            "email": email,
            "name": name,
            "picture": picture
        }

        return jsonify({
            "success": True,
            "user": {
                "id": user_id,
                "email": email,
                "name": name,
                "picture": picture
            }
        })

    except ValueError as e:
        return jsonify({"error": "トークンの検証に失敗しました"}), 401
    except Exception as e:
        return jsonify({"error": "ログインに失敗しました"}), 500

@auth_bp.route("/logout", methods=["POST"])
def logout():
    """ユーザーをログアウトさせる"""
    session.pop("user", None)
    return jsonify({"success": True, "message": "ログアウトしました"})

@auth_bp.route("/me", methods=["GET"])
def get_current_user():
    """現在のユーザー情報を取得"""
    user = session.get("user")
    if user:
        return jsonify({"user": user})
    else:
        return jsonify({"user": None}), 401

def require_auth(f):
    """認証が必要なエンドポイント用のデコレータ"""
    def decorated_function(*args, **kwargs):
        if "user" not in session:
            return jsonify({"error": "認証が必要です"}), 401
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function
