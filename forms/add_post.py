from flask_wtf import FlaskForm
from wtforms.fields.simple import SubmitField, StringField, TextAreaField, FileField, MultipleFileField
from wtforms.validators import DataRequired


class AddPostForm(FlaskForm):
    title = StringField('Заголовок', validators=[DataRequired()])
    content = TextAreaField('Текст поста', validators=[DataRequired()])
    photos = MultipleFileField('Выбрать фото')
    submit = SubmitField('Опубликовать')