from flask_wtf import FlaskForm
from wtforms.fields.simple import StringField, MultipleFileField
from wtforms.validators import DataRequired


class AddAudienceForm(FlaskForm):
    title = StringField('Заголовок', validators=[DataRequired()])
    photos = MultipleFileField('Выбрать фото')