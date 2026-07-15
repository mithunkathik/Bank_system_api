from common.extensions import db
from branch.models import Branch
from branch.schemas import BranchSchema

branch_schema = BranchSchema()
branches_schema = BranchSchema(many = True)

class BranchService:
    def create(data):
        try:
            if Branch.query.filter_by(ifsc_code = data['ifsc_code']).first():
                return {'status_code':400, 'message':'IFSC already exists', 'data':{}}, 400
            branch = Branch(**data)
            db.session.add(branch)
            db.session.commit()
            return {'status_code':201, 'message':f'Branch Created Successfully', 'data':branch_schema.dump(branch)}, 201
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500
        
    def get_all():
        try:
            branches = Branch.query.filter_by(is_deleted = False).all()
            return {'status_code':200, 'message':f'All Branch Retreived Successfully', 'data':branches_schema.dump(branches)}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500
        
    def get(id):
        try:
            branch = Branch.query.filter_by(branch_id = id, is_deleted = False).all()
            if not branch:
                return {'status_code': 400, 'message':'Invalid Branch','data':{}}, 400
            return {'status_code':200, 'message':f'Branch Detail Retreived Successfully', 'data':branches_schema.dump(branch)}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500

    def update(id, data):
        try:
            branch = Branch.query.filter_by(branch_id = id, is_deleted = False).first()
            if not branch:
                return {'status_code': 400, 'message':'Invalid Branch','data':{}}, 400
            for field in ['bank_name','branch_address','ifsc_code']:
                if field in data:
                    setattr(branch, field, data[field]) 
                    db.session.commit()
                    return {'status_code':200, 'message':'Branch Details Updated Successfully', 'data':branch_schema.dump(branch)}, 200            
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500

    def delete(id):
        try:
            branch = Branch.query.filter_by(branch_id = id).first()
            if not branch:
                return {'status_code': 400, 'message':'Invalid Branch','data':{}}, 400
            if branch.is_deleted == True:
                return {'status_code': 400, 'message':'Branch is Already Deleted pls Contact Admin','data':{}}, 400
            branch.is_deleted = True
            db.session.commit()
            return {'status_code': 200, 'message':'Branch Deleted Successfully','data':{}}, 200
        except Exception as e:
            return {'status_code':500, 'message':f'{e}', 'data':{}}, 500