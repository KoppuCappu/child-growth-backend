from flask import Blueprint, request, jsonify, session
import logging

logging.basicConfig(level=logging.INFO)
from src.models.user import db
from src.models.child import Child
from src.routes.auth import require_auth

child_bp = Blueprint('child', __name__)

@child_bp.route('/child', methods=['GET'])
@require_auth
def get_child():
    """現在のユーザーの子供情報を取得"""
    try:
        user_id = session['user']['id']
        child = Child.query.filter_by(user_id=user_id).first()
        
        if child:
            return jsonify({
                'success': True,
                'child': child.to_dict()
            })
        else:
            return jsonify({
                'success': True,
                'child': None
            })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@child_bp.route('/child', methods=['POST'])
@require_auth
def create_child():
    logging.info(f"create_child endpoint called")
    logging.info(f"Request Headers: {request.headers}")
    logging.info(f"Session data: {session}")
    """子供の基本情報を作成"""
    try:
        user_id = session["user"]["id"]
        data = request.get_json()
        logging.info(f"Request data: {data}")
        
        # 既存の子供情報があるかチェック
        existing_child = Child.query.filter_by(user_id=user_id).first()
        if existing_child:
            return jsonify({'error': '子供の情報は既に登録されています'}), 400
        
        # 必須フィールドのバリデーション
        required_fields = ['name', 'gender', 'birth_date']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'{field}は必須です'}), 400
        
        # 性別のバリデーション
        if data.get('gender') not in ['boy', 'girl']:
            return jsonify({'error': '性別は boy または girl である必要があります'}), 400
        
        # 子供情報を作成
        child = Child.create_from_dict(data, user_id)
        logging.info(f"Child object created: {child}")
        db.session.add(child)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'child': child.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@child_bp.route('/child', methods=['PUT'])
@require_auth
def update_child():
    """子供の基本情報を更新"""
    try:
        user_id = session['user']['id']
        data = request.get_json()
        
        child = Child.query.filter_by(user_id=user_id).first()
        if not child:
            return jsonify({'error': '子供の情報が見つかりません'}), 404
        
        # 更新可能なフィールドを更新
        if 'name' in data:
            child.name = data['name']
        if 'gender' in data and data['gender'] in ['boy', 'girl']:
            child.gender = data['gender']
        if 'birth_date' in data:
            from datetime import datetime
            child.birth_date = datetime.fromisoformat(data['birth_date']).date()
        if 'birth_height' in data:
            child.birth_height = data['birth_height']
        if 'birth_weight' in data:
            child.birth_weight = data['birth_weight']
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'child': child.to_dict()
        })
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@child_bp.route('/child/setup-status', methods=['GET'])
@require_auth
def get_setup_status():
    """初期設定が完了しているかどうかを確認"""
    try:
        user_id = session['user']['id']
        child = Child.query.filter_by(user_id=user_id).first()
        
        return jsonify({
            'success': True,
            'setup_completed': child is not None
        })
        
    except Exception as e:
        logging.error(f"Error in get_setup_status: {str(e)}", exc_info=True)
        return jsonify({"error": str(e)}), 500