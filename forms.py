from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed, FileRequired
from wtforms import StringField, PasswordField, SubmitField, BooleanField, SelectField, TextAreaField, IntegerField
from wtforms.validators import DataRequired, Email, Length, EqualTo, Optional, NumberRange


class LoginForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired()])
    remember_me = BooleanField('记住我')
    submit = SubmitField('登录')


class JobseekerRegisterForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired(), Length(min=6, max=128)])
    confirm_password = PasswordField('确认密码', validators=[DataRequired(), EqualTo('password')])
    name = StringField('姓名', validators=[DataRequired(), Length(max=50)])
    submit = SubmitField('注册')


class CompanyRegisterForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired(), Length(min=6, max=128)])
    confirm_password = PasswordField('确认密码', validators=[DataRequired(), EqualTo('password')])
    name = StringField('公司名称', validators=[DataRequired(), Length(max=100)])
    submit = SubmitField('注册')


class JobseekerProfileForm(FlaskForm):
    name = StringField('姓名', validators=[DataRequired(), Length(max=50)])
    gender = SelectField('性别', choices=[('', '请选择'), ('男', '男'), ('女', '女')], validators=[Optional()])
    age = IntegerField('年龄', validators=[Optional(), NumberRange(min=16, max=70)])
    phone = StringField('手机号', validators=[Optional(), Length(max=20)])
    education = SelectField('学历', choices=[
        ('', '请选择'),
        ('大专', '大专'),
        ('本科', '本科'),
        ('硕士', '硕士'),
        ('博士', '博士'),
        ('其他', '其他')
    ], validators=[Optional()])
    major = StringField('专业', validators=[Optional(), Length(max=100)])
    experience = SelectField('工作经验', choices=[
        ('', '请选择'),
        ('应届生', '应届生'),
        ('1年以内', '1年以内'),
        ('1-3年', '1-3年'),
        ('3-5年', '3-5年'),
        ('5-10年', '5-10年'),
        ('10年以上', '10年以上')
    ], validators=[Optional()])
    expected_salary = StringField('期望薪资', validators=[Optional(), Length(max=50)])
    expected_position = StringField('期望职位', validators=[Optional(), Length(max=100)])
    city = StringField('所在城市', validators=[Optional(), Length(max=50)])
    skills = TextAreaField('技能特长', validators=[Optional()])
    self_intro = TextAreaField('自我介绍', validators=[Optional()])
    resume = FileField('上传简历', validators=[
        Optional(),
        FileAllowed(['pdf', 'doc', 'docx', 'txt'], '只支持 PDF、DOC、DOCX、TXT 格式')
    ])
    submit = SubmitField('保存修改')


class CompanyProfileForm(FlaskForm):
    name = StringField('公司名称', validators=[DataRequired(), Length(max=100)])
    industry = SelectField('所属行业', choices=[
        ('', '请选择'),
        ('互联网/IT', '互联网/IT'),
        ('金融', '金融'),
        ('教育', '教育'),
        ('医疗健康', '医疗健康'),
        ('制造业', '制造业'),
        ('消费品', '消费品'),
        ('房地产', '房地产'),
        ('服务业', '服务业'),
        ('其他', '其他')
    ], validators=[Optional()])
    company_type = SelectField('公司类型', choices=[
        ('', '请选择'),
        ('国企', '国企'),
        ('民企', '民企'),
        ('外企', '外企'),
        ('合资', '合资'),
        ('上市公司', '上市公司'),
        ('创业公司', '创业公司'),
        ('其他', '其他')
    ], validators=[Optional()])
    size = SelectField('公司规模', choices=[
        ('', '请选择'),
        ('0-20人', '0-20人'),
        ('20-99人', '20-99人'),
        ('100-499人', '100-499人'),
        ('500-999人', '500-999人'),
        ('1000-9999人', '1000-9999人'),
        ('10000人以上', '10000人以上')
    ], validators=[Optional()])
    city = StringField('所在城市', validators=[Optional(), Length(max=50)])
    address = StringField('详细地址', validators=[Optional(), Length(max=255)])
    phone = StringField('联系电话', validators=[Optional(), Length(max=20)])
    website = StringField('公司官网', validators=[Optional(), Length(max=255)])
    description = TextAreaField('公司简介', validators=[Optional()])
    submit = SubmitField('保存修改')


class JobForm(FlaskForm):
    title = StringField('职位名称', validators=[DataRequired(), Length(max=100)])
    salary_min = IntegerField('最低薪资(K)', validators=[Optional(), NumberRange(min=0)])
    salary_max = IntegerField('最高薪资(K)', validators=[Optional(), NumberRange(min=0)])
    salary_type = SelectField('薪资类型', choices=[
        ('月薪', '月薪'),
        ('年薪', '年薪')
    ], default='月薪')
    city = StringField('工作城市', validators=[Optional(), Length(max=50)])
    district = StringField('所在区域', validators=[Optional(), Length(max=50)])
    experience = SelectField('工作经验', choices=[
        ('', '不限'),
        ('应届生', '应届生'),
        ('1年以内', '1年以内'),
        ('1-3年', '1-3年'),
        ('3-5年', '3-5年'),
        ('5-10年', '5-10年'),
        ('10年以上', '10年以上')
    ], validators=[Optional()])
    education = SelectField('学历要求', choices=[
        ('', '不限'),
        ('大专', '大专'),
        ('本科', '本科'),
        ('硕士', '硕士'),
        ('博士', '博士')
    ], validators=[Optional()])
    job_type = SelectField('工作类型', choices=[
        ('全职', '全职'),
        ('兼职', '兼职'),
        ('实习', '实习'),
        ('远程', '远程')
    ], default='全职')
    publish_type = SelectField('发布方式', choices=[
        ('线上', '线上'),
        ('线下', '线下')
    ], default='线上')
    department = StringField('所属部门', validators=[Optional(), Length(max=100)])
    description = TextAreaField('职位描述', validators=[DataRequired()])
    requirements = TextAreaField('任职要求', validators=[DataRequired()])
    benefits = TextAreaField('福利待遇', validators=[Optional()])
    address = StringField('工作地址', validators=[Optional(), Length(max=255)])
    contact_name = StringField('联系人', validators=[Optional(), Length(max=50)])
    contact_phone = StringField('联系电话', validators=[Optional(), Length(max=20)])
    contact_email = StringField('联系邮箱', validators=[Optional(), Email()])
    submit = SubmitField('发布职位')


class ApplicationForm(FlaskForm):
    cover_letter = TextAreaField('求职信', validators=[Optional()])
    resume = FileField('上传简历', validators=[
        Optional(),
        FileAllowed(['pdf', 'doc', 'docx', 'txt'], '只支持 PDF、DOC、DOCX、TXT 格式')
    ])
    submit = SubmitField('提交申请')


class ApplicationFeedbackForm(FlaskForm):
    status = SelectField('处理状态', choices=[
        ('待审阅', '待审阅'),
        ('已查看', '已查看'),
        ('面试邀请', '面试邀请'),
        ('录用', '录用'),
        ('不合适', '不合适')
    ], validators=[DataRequired()])
    feedback = TextAreaField('反馈意见', validators=[Optional()])
    submit = SubmitField('保存反馈')


class SearchForm(FlaskForm):
    keyword = StringField('搜索关键词', validators=[Optional()])
    city = StringField('城市', validators=[Optional()])
    submit = SubmitField('搜索')
