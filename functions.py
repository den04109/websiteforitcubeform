def get_all_users():
    db_sess = db_session.create_session()
    all_users = db_sess.query(User).all()
    return all_users

def get_all_audiences():
    db_sess = db_session.create_session()
    all_audiences = db_sess.query(Audience).all()
    return all_audiences

def get_all_teachers():
    db_sess = db_session.create_session()
    all_teachers = db_sess.query(Teacher).all()
    return all_teachers

def get_all_courses():
    db_sess = db_session.create_session()
    all_courses = db_sess.query(Course).all()
    return all_courses

def get_all_posts():
    db_sess = db_session.create_session()
    all_posts = db_sess.query(Post).all()
    return all_posts

def get_one_taecher(id):
    db_sess = db_session.create_session()
    teacher = db_sess.query(Teacher).filter(Teacher.id == id).first()
    return teacher

def get_one_user(id):
    db_sess = db_session.create_session()
    user = db_sess.query(User).filter(User.id == id).first()
    return user

def get_one_audience(id):
    db_sess = db_session.create_session()
    audience = db_sess.query(Audience).filter(Audience.id == id).first()
    return audience

def get_one_course(id):
    db_sess = db_session.create_session()
    course = db_sess.query(Course).filter(Course.id == id).first()
    return course

def get_one_post(id):
    db_sess = db_session.create_session()
    post = db_sess.query(Post).filter(Post.id == id).first()
    return post

def delete_one_post(id):
    db_sess = db_session.create_session()
    post = db_sess.query(Post).filter(Post.id == id).first()
    if post:
        db_sess.delete(post)
        db_sess.commit()

def delete_one_course(id):
    db_sess = db_session.create_session()
    course = db_sess.query(Course).filter(Course.id == id).first()
    if course:
        db_sess.delete(course)
        db_sess.commit()

def delete_one_teacher(id):
    db_sess = db_session.create_session()
    teacher = db_sess.query(Teacher).filter(Teacher.id == id).first()
    if teacher:
        db_sess.delete(teacher)
        db_sess.commit()

def delete_one_audience(id):
    db_sess = db_session.create_session()
    audience = db_sess.query(Audience).filter(Audience.id == id).first()
    if audience:
        db_sess.delete(audience)
        db_sess.commit()

def delete_one_user(id):
    db_sess = db_session.create_session()
    user = db_sess.query(User).filter(User.id == id).first()
    if user:
        db_sess.delete(user)
        db_sess.commit()