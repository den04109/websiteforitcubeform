from flask_wtf import FlaskForm
from wtforms.fields.simple import StringField
from wtforms.validators import DataRequired


class AddTeacherForm(FlaskForm):
    name = StringField('Имя', validators=[DataRequired()])
    second_name = StringField('Фамилия', validators=[DataRequired()])
    third_name = StringField('Отчество', validators=[DataRequired()])