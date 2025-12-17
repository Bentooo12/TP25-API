from flask import Flask, request, jsonify

app=Flask(__name__)

@app.route('/students', methods=['POST'])
def nhapdulieu():
    data=request.json
    students=data.get('students')
    if not students:
        return jsonify({
        "status": "error",
        "message": "Dữ liệu không hợp lệ. Vui lòng kiểm tra lại các trường thông tin."
        })
    soluong=0
    all_students=[]
    duplicate_students=[]
    eligible_students=[]
    check=True
    for student in students:
        student_id=student.get('student_id',None)
        name=student.get('name',None)
        age=student.get('age',None)
        gender=student.get('gender',None)
        soluong+=1
        all_students.append({
            "student_id": student_id,
            "name": name,
            "age": age,
            "gender": gender
        })
        if not student_id or not name or not age or not gender:
            check=False
        if all_students.count(student)>1:
            duplicate_students.append({
            "student_id": student_id,
            "name": name,
            "age": age,
            "gender": gender
        })
        if age<23 and duplicate_students.count(student)==0:
            eligible_students.append({
            "student_id": student_id,
            "name": name,
            "age": age,
            "gender": gender
        })
    if(check):
        return jsonify({
            "status": "success",
            "message": "Danh sách đã được xử lý thành công.",
            "total_students": soluong,
            "duplicate_students": duplicate_students,
            "students_eligible_for_free_ticket": eligible_students
        })
    else:
        return jsonify({
            "status": "error",
            "message": "Dữ liệu không hợp lệ. Vui lòng kiểm tra lại các trường thông tin."
        })


@app.route('/')
def index():
    return f"Hello TRAINEE PROGRAM 2025"
if __name__=='__main__':
    app.run(debug=True)