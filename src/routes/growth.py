from flask import Blueprint, request, jsonify, session
from datetime import datetime
from src.models.growth import GrowthRecord, Vaccination, DiaryEntry, db
from src.routes.auth import require_auth

growth_bp = Blueprint('growth', __name__)

# 成長記録関連のAPI
@growth_bp.route('/growth-records', methods=['GET'])
@require_auth
def get_growth_records():
    """ユーザーの成長記録一覧を取得"""
    user_id = session['user']['id']
    records = GrowthRecord.query.filter_by(user_id=user_id).order_by(GrowthRecord.date.asc()).all()
    return jsonify([record.to_dict() for record in records])

@growth_bp.route('/growth-records', methods=['POST'])
@require_auth
def create_growth_record():
    """新しい成長記録を作成"""
    user_id = session['user']['id']
    data = request.get_json()
    
    try:
        record = GrowthRecord(
            user_id=user_id,
            date=datetime.strptime(data['date'], '%Y-%m-%d').date(),
            height=float(data['height']) if data.get('height') else None,
            weight=float(data['weight']) if data.get('weight') else None,
            notes=data.get('notes', '')
        )
        
        db.session.add(record)
        db.session.commit()
        
        return jsonify(record.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': '記録の作成に失敗しました'}), 400

@growth_bp.route('/growth-records/<int:record_id>', methods=['PUT'])
@require_auth
def update_growth_record(record_id):
    """成長記録を更新"""
    user_id = session['user']['id']
    record = GrowthRecord.query.filter_by(id=record_id, user_id=user_id).first()
    
    if not record:
        return jsonify({'error': '記録が見つかりません'}), 404
    
    data = request.get_json()
    
    try:
        if 'date' in data:
            record.date = datetime.strptime(data['date'], '%Y-%m-%d').date()
        if 'height' in data:
            record.height = float(data['height']) if data['height'] else None
        if 'weight' in data:
            record.weight = float(data['weight']) if data['weight'] else None
        if 'notes' in data:
            record.notes = data['notes']
        
        record.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify(record.to_dict())
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': '記録の更新に失敗しました'}), 400

@growth_bp.route('/growth-records/<int:record_id>', methods=['DELETE'])
@require_auth
def delete_growth_record(record_id):
    """成長記録を削除"""
    user_id = session['user']['id']
    record = GrowthRecord.query.filter_by(id=record_id, user_id=user_id).first()
    
    if not record:
        return jsonify({'error': '記録が見つかりません'}), 404
    
    try:
        db.session.delete(record)
        db.session.commit()
        return jsonify({'message': '記録を削除しました'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': '記録の削除に失敗しました'}), 400

# 予防接種記録関連のAPI
@growth_bp.route('/vaccinations', methods=['GET'])
@require_auth
def get_vaccinations():
    """ユーザーの予防接種記録一覧を取得"""
    user_id = session['user']['id']
    vaccinations = Vaccination.query.filter_by(user_id=user_id).order_by(Vaccination.date.asc()).all()
    return jsonify([vaccination.to_dict() for vaccination in vaccinations])

@growth_bp.route('/vaccinations', methods=['POST'])
@require_auth
def create_vaccination():
    """新しい予防接種記録を作成"""
    user_id = session['user']['id']
    data = request.get_json()
    
    try:
        vaccination = Vaccination(
            user_id=user_id,
            date=datetime.strptime(data['date'], '%Y-%m-%d').date(),
            vaccine=data['vaccine'],
            notes=data.get('notes', '')
        )
        
        db.session.add(vaccination)
        db.session.commit()
        
        return jsonify(vaccination.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': '予防接種記録の作成に失敗しました'}), 400

@growth_bp.route('/vaccinations/<int:vaccination_id>', methods=['DELETE'])
@require_auth
def delete_vaccination(vaccination_id):
    """予防接種記録を削除"""
    user_id = session['user']['id']
    vaccination = Vaccination.query.filter_by(id=vaccination_id, user_id=user_id).first()
    
    if not vaccination:
        return jsonify({'error': '記録が見つかりません'}), 404
    
    try:
        db.session.delete(vaccination)
        db.session.commit()
        return jsonify({'message': '予防接種記録を削除しました'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': '記録の削除に失敗しました'}), 400

# 成長日記関連のAPI
@growth_bp.route('/diary-entries', methods=['GET'])
@require_auth
def get_diary_entries():
    """ユーザーの成長日記一覧を取得"""
    user_id = session['user']['id']
    entries = DiaryEntry.query.filter_by(user_id=user_id).order_by(DiaryEntry.date.desc()).all()
    return jsonify([entry.to_dict() for entry in entries])

@growth_bp.route('/diary-entries', methods=['POST'])
@require_auth
def create_diary_entry():
    """新しい成長日記を作成"""
    user_id = session['user']['id']
    data = request.get_json()
    
    try:
        entry = DiaryEntry(
            user_id=user_id,
            date=datetime.strptime(data['date'], '%Y-%m-%d').date(),
            title=data['title'],
            content=data['content']
        )
        
        db.session.add(entry)
        db.session.commit()
        
        return jsonify(entry.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': '日記の作成に失敗しました'}), 400

@growth_bp.route('/diary-entries/<int:entry_id>', methods=['DELETE'])
@require_auth
def delete_diary_entry(entry_id):
    """成長日記を削除"""
    user_id = session['user']['id']
    entry = DiaryEntry.query.filter_by(id=entry_id, user_id=user_id).first()
    
    if not entry:
        return jsonify({'error': '日記が見つかりません'}), 404
    
    try:
        db.session.delete(entry)
        db.session.commit()
        return jsonify({'message': '日記を削除しました'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': '日記の削除に失敗しました'}), 400
