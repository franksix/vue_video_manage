from flask import Flask, jsonify, request, send_from_directory
import datetime
import pymysql
import os
import uuid
import shutil
import math

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# 👇 彻底放开上传大小限制（实际上 Flask 默认不限制，但写上这行代表我们的态度）
app.config['MAX_CONTENT_LENGTH'] = None 

@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

def get_db():
    return pymysql.connect(
        host='localhost', user='root', password='909090',
        database='video_manage_db', charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

# ==========================================
# 1. 用户相关接口
# ==========================================
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    db = get_db(); cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (data.get('username'), data.get('password')))
    user = cursor.fetchone(); db.close()
    if user: return jsonify({"code": 200, "message": "登录成功", "data": user})
    return jsonify({"code": 400, "message": "账号或密码错误"})

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    db = get_db(); cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username=%s", (data.get('username'),))
    if cursor.fetchone():
        db.close(); return jsonify({"code": 400, "message": "该账号已被注册"})
    sql = "INSERT INTO users (username, password, age, gender) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (data.get('username'), data.get('password'), data.get('age'), data.get('gender')))
    db.commit(); db.close()
    return jsonify({"code": 200, "message": "注册成功"})

@app.route('/user/info', methods=['GET'])
def get_user_info():
    db = get_db(); cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username=%s", (request.args.get('username'),))
    user = cursor.fetchone(); db.close()
    if user: return jsonify({"code": 200, "data": user})
    return jsonify({"code": 404, "message": "用户不存在"})

@app.route('/user/info', methods=['PUT'])
def update_user_info():
    data = request.json; db = get_db(); cursor = db.cursor()
    sql = "UPDATE users SET nickname=%s, email=%s, phone=%s, bio=%s, avatar=%s WHERE username=%s"
    cursor.execute(sql, (data.get('nickname'), data.get('email'), data.get('phone'), data.get('bio'), data.get('avatar'), data.get('username')))
    db.commit(); db.close()
    return jsonify({"code": 200, "message": "信息更新成功"})

@app.route('/user/password', methods=['PUT'])
def update_password():
    data = request.json; db = get_db(); cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (data.get('username'), data.get('oldPassword')))
    if not cursor.fetchone():
        db.close(); return jsonify({"code": 400, "message": "旧密码错误"})
    cursor.execute("UPDATE users SET password=%s WHERE username=%s", (data.get('newPassword'), data.get('username')))
    db.commit(); db.close()
    return jsonify({"code": 200, "message": "密码修改成功"})

# ==========================================
# 2. 文件上传接口 (头像和视频分目录)
# ==========================================
@app.route('/user/upload-avatar', methods=['POST'])
def upload_avatar():
    file = request.files.get('file')
    if not file: return jsonify({"code": 400, "message": "没有找到文件"})
    upload_dir = os.path.join(BASE_DIR, '..', 'uploads', 'avatars')
    os.makedirs(upload_dir, exist_ok=True)
    ext = file.filename.rsplit('.', 1)[-1].lower()
    filename = f"{uuid.uuid4().hex}.{ext}"
    file.save(os.path.join(upload_dir, filename))
    return jsonify({"code": 200, "url": f"http://127.0.0.1:5000/uploads/avatars/{filename}"})

@app.route('/video/upload', methods=['POST'])
def upload_video():
    file = request.files.get('file')
    if not file: return jsonify({"code": 400, "message": "没有找到视频文件"})
    
    upload_dir = os.path.join(BASE_DIR, '..', 'uploads', 'videos')
    os.makedirs(upload_dir, exist_ok=True)
    
    ext = file.filename.rsplit('.', 1)[-1].lower()
    filename = f"{uuid.uuid4().hex}.{ext}"
    filepath = os.path.join(upload_dir, filename)
    
    try:
        # 👇 使用流式分块读取并写入，极其省内存，3G也不怕
        with open(filepath, 'wb') as f:
            shutil.copyfileobj(file.stream, f)
            
        return jsonify({"code": 200, "url": f"http://127.0.0.1:5000/uploads/videos/{filename}"})
    except Exception as e:
        print(f"🔥 视频保存失败: {e}")
        return jsonify({"code": 500, "message": "服务器保存视频失败"})

@app.route('/uploads/<folder>/<filename>')
def serve_uploads(folder, filename):
    upload_dir = os.path.join(BASE_DIR, '..', 'uploads', folder)
    return send_from_directory(upload_dir, filename)

# ==========================================
# 3. 视频管理接口 (全部接入 MySQL)
# ==========================================
@app.route('/videoList', methods=['GET'])
def get_video_list():
    search_type = request.args.get('videoType', '')
    db = get_db(); cursor = db.cursor()
    if search_type:
        cursor.execute("SELECT * FROM videos WHERE videoType LIKE %s ORDER BY videoId DESC", (f"%{search_type}%",))
    else:
        cursor.execute("SELECT * FROM videos ORDER BY videoId DESC")
    videos = cursor.fetchall(); db.close()
    return jsonify({"data": videos})

@app.route('/videoAdd', methods=['POST'])
def add_video():
    data = request.json; db = get_db(); cursor = db.cursor()
    today = datetime.datetime.now().strftime('%Y-%m-%d')
    sql = "INSERT INTO videos (videoTitle, videoArea, pushDate, videoType, videoDesc, videoUrl) VALUES (%s, %s, %s, %s, %s, %s)"
    cursor.execute(sql, (data.get('videoTitle'), data.get('videoArea'), today, data.get('videoType'), data.get('videoDesc'), data.get('videoUrl')))
    db.commit(); db.close()
    return jsonify({"code": 200, "message": "视频添加成功"})

@app.route('/videoDelete', methods=['DELETE'])
def delete_video():
    video_id = request.args.get('id')
    db = get_db(); cursor = db.cursor()
    cursor.execute("DELETE FROM videos WHERE videoId=%s", (video_id,))
    db.commit(); db.close()
    return jsonify({"code": 200, "message": "删除成功"})

@app.route('/videoEdit', methods=['PUT'])
def edit_video():
    data = request.json; db = get_db(); cursor = db.cursor()
    sql = "UPDATE videos SET videoTitle=%s, videoArea=%s, videoType=%s, videoDesc=%s WHERE videoId=%s"
    cursor.execute(sql, (data.get('videoTitle'), data.get('videoArea'), data.get('videoType'), data.get('videoDesc'), data.get('videoId')))
    db.commit(); db.close()
    return jsonify({"code": 200, "message": "更新成功"})

# ==========================================
# 4. 数据统计图表接口 (使用 SQL 聚合)
# ==========================================
@app.route('/chart/play', methods=['GET'])
def get_play_chart():
    db = get_db(); cursor = db.cursor()
    # 按日期分组，求和播放量
    cursor.execute("SELECT pushDate as date, SUM(playCount) as total FROM videos GROUP BY pushDate ORDER BY pushDate")
    result = cursor.fetchall(); db.close()
    return jsonify({"days": [r['date'] for r in result], "values": [r['total'] for r in result]})

@app.route('/chart/zan', methods=['GET'])
def get_zan_chart():
    db = get_db(); cursor = db.cursor()
    # 按类型分组，求和点赞量
    cursor.execute("SELECT videoType as name, SUM(likeCount) as value FROM videos GROUP BY videoType")
    result = cursor.fetchall(); db.close()
    return jsonify({"data": result})

@app.route('/chart/area', methods=['GET'])
def get_area_chart():
    db = get_db(); cursor = db.cursor()
    # 按分区分组，统计播放量和数量
    cursor.execute("SELECT videoArea as name, SUM(playCount) as totalPlay, COUNT(*) as count FROM videos GROUP BY videoArea")
    result = cursor.fetchall(); db.close()
    
    radar_data = {"areas": [r['name'] for r in result], "values": [r['totalPlay'] for r in result]}
    treemap_data = [{"name": r['name'], "value": r['count']} for r in result]
    return jsonify({"radarData": radar_data, "treemapData": treemap_data})

# 1. 接收切片接口
@app.route('/video/upload_chunk', methods=['POST'])
def upload_chunk():
    chunk = request.files.get('chunk')
    chunk_index = request.form.get('index')
    chunk_name = request.form.get('chunkName') # 用文件hash作为文件夹名，防止冲突
    
    if not chunk:
        return jsonify({"code": 400, "message": "切片未找到"})
        
    # 创建临时存放切片的文件夹
    temp_dir = os.path.join(BASE_DIR, '..', 'uploads', 'temp', chunk_name)
    os.makedirs(temp_dir, exist_ok=True)
    
    # 保存切片
    chunk.save(os.path.join(temp_dir, f"{chunk_index}.part"))
    
    return jsonify({"code": 200, "message": f"切片 {chunk_index} 上传成功"})

# 2. 合并切片接口
@app.route('/video/merge_chunks', methods=['POST'])
def merge_chunks():
    data = request.json
    chunk_name = data.get('chunkName')
    filename = data.get('filename')
    total_chunks = data.get('totalChunks')
    
    temp_dir = os.path.join(BASE_DIR, '..', 'uploads', 'temp', chunk_name)
    upload_dir = os.path.join(BASE_DIR, '..', 'uploads', 'videos')
    os.makedirs(upload_dir, exist_ok=True)
    
    # 生成最终的唯一文件名
    ext = filename.rsplit('.', 1)[-1].lower()
    final_filename = f"{uuid.uuid4().hex}.{ext}"
    final_filepath = os.path.join(upload_dir, final_filename)
    
    try:
        # 按顺序拼接文件
        with open(final_filepath, 'wb') as final_file:
            for i in range(int(total_chunks)):
                chunk_path = os.path.join(temp_dir, f"{i}.part")
                if os.path.exists(chunk_path):
                    with open(chunk_path, 'rb') as chunk_file:
                        final_file.write(chunk_file.read())
                    os.remove(chunk_path) # 合并完就删掉
                else:
                    return jsonify({"code": 400, "message": f"缺少切片 {i}"})
                    
        # 删掉临时文件夹
        os.rmdir(temp_dir)
        
        return jsonify({
            "code": 200, 
            "message": "合并成功",
            "url": f"http://127.0.0.1:5000/uploads/videos/{final_filename}"
        })
    except Exception as e:
        print(f"合并出错: {e}")
        return jsonify({"code": 500, "message": "合并失败"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)