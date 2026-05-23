# 智聘网 - 轻量级招聘平台

一个基于 Python + Flask + MySQL 的轻量级招聘网站，类似拉勾网的简化版本。

## 功能特性

### 求职者功能
- ✅ 用户注册、登录、登出
- ✅ 个人资料编辑（姓名、性别、年龄、联系方式、学历、专业、工作经验等）
- ✅ 简历上传（支持 PDF、DOC、DOCX、TXT 格式）
- ✅ 职位搜索（关键词、城市）
- ✅ 职位列表浏览、详情查看
- ✅ 公司列表浏览、详情查看
- ✅ 在线申请职位（支持使用已上传简历或上传新简历）
- ✅ 个人仪表盘（申请记录统计、申请状态跟踪）
- ✅ 接收企业反馈

### 企业功能
- ✅ 企业注册、登录、登出
- ✅ 企业信息编辑（公司名称、行业、类型、规模、地址、简介等）
- ✅ 职位发布管理（创建、编辑、删除、上下线）
- ✅ 支持线上/线下发布方式
- ✅ 申请审阅（查看求职者信息、下载简历）
- ✅ 申请状态管理（待审阅、已查看、面试邀请、录用、不合适）
- ✅ 发送反馈给求职者
- ✅ 企业管理仪表盘（职位统计、申请统计）

### 公共功能
- ✅ 首页展示（热门职位、最新职位、热门企业）
- ✅ 职位搜索（关键词、城市）
- ✅ 公司搜索（关键词、城市）
- ✅ 分页浏览
- ✅ 响应式设计，支持移动端
- ✅ CSRF 保护
- ✅ 完善的错误处理（403、404、500）

## 技术栈

- **后端**: Python 3.9+、Flask 3.0、Flask-SQLAlchemy、Flask-Login、Flask-WTF
- **前端**: Jinja2 模板、Bootstrap 5.3、Bootstrap Icons
- **数据库**: MySQL 5.7+ / 8.0+
- **其他**: PyMySQL、Werkzeug、python-dotenv

## 快速开始

### 1. 环境准备

确保你已经安装了：
- Python 3.9 或更高版本
- MySQL 5.7 或 8.0+
- pip 包管理器

### 2. 克隆项目

```bash
cd e:\zhuomian\招聘网站
```

### 3. 创建虚拟环境（推荐）

```bash
python -m venv venv
venv\Scripts\activate
```

### 4. 安装依赖

```bash
pip install -r requirements.txt
```

### 5. 配置数据库

#### 5.1 创建 MySQL 数据库

登录 MySQL：
```bash
mysql -u root -p
```

创建数据库：
```sql
CREATE DATABASE job_recruitment CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

#### 5.2 配置环境变量

复制 `.env.example` 为 `.env` 并修改配置：

```bash
copy .env.example .env
```

编辑 `.env` 文件：
```env
SECRET_KEY=your-secret-key-here
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=job_recruitment
```

或者直接修改 `config.py` 中的默认配置。

### 6. 初始化数据库并导入种子数据

```bash
python seed_data.py
```

这个脚本会：
- 删除所有现有表（如果存在）
- 创建所有数据表
- 插入测试数据

种子数据包含：
- 5 个求职者账号（密码均为 `123456`）
- 9 个企业账号（密码均为 `123456`）
- 17 个职位（覆盖多个行业和城市）
- 10 条申请记录（不同状态）

### 7. 启动应用

```bash
python app.py
```

应用将在 `http://localhost:5000` 启动。

### 8. 测试账号

#### 求职者账号（密码均为 `123456`）
- 张三 - `zhangsan@example.com`
- 李四 - `lisi@example.com`
- 王五 - `wangwu@example.com`
- 赵六 - `zhaoliu@example.com`
- 孙七 - `sunqi@example.com`

#### 企业账号（密码均为 `123456`）
- 阿里巴巴 - `hr@alibaba.com`
- 腾讯科技 - `hr@tencent.com`
- 字节跳动 - `hr@bytedance.com`
- 美团点评 - `hr@meituan.com`
- 小米科技 - `hr@xiaomi.com`
- 京东集团 - `hr@jd.com`
- 网易公司 - `hr@netease.com`
- 拼多多 - `hr@pinduoduo.com`
- 智创科技 - `hr@startup.com`

## 项目结构

```
招聘网站/
├── app.py                      # 主应用文件，包含所有路由
├── config.py                   # 配置文件
├── models.py                   # 数据库模型
├── forms.py                    # 表单验证
├── seed_data.py                # 种子数据脚本
├── requirements.txt            # Python 依赖
├── .env.example                # 环境变量示例
├── README.md                   # 项目说明文档
├── static/                     # 静态文件
│   └── css/
│       └── style.css           # 自定义样式
├── templates/                  # Jinja2 模板
│   ├── base.html               # 基础模板
│   ├── index.html              # 首页
│   ├── login.html              # 登录页
│   ├── register_jobseeker.html # 求职者注册
│   ├── register_company.html   # 企业注册
│   ├── job_list.html           # 职位列表
│   ├── job_detail.html         # 职位详情
│   ├── apply_job.html          # 申请职位
│   ├── company_list.html       # 公司列表
│   ├── company_detail.html     # 公司详情
│   ├── jobseeker_dashboard.html # 求职者仪表盘
│   ├── jobseeker_profile.html  # 求职者个人资料
│   ├── company_dashboard.html  # 企业仪表盘
│   ├── company_profile.html    # 企业信息
│   ├── job_form.html           # 职位发布/编辑
│   ├── review_application.html # 审阅申请
│   └── errors/                 # 错误页面
│       ├── 403.html
│       ├── 404.html
│       └── 500.html
└── uploads/                    # 上传文件目录（自动创建）
    └── resumes/                # 简历上传目录
```

## 数据库模型

### User（用户表）
- 通用用户信息，包含邮箱、密码、用户类型
- 分为 `jobseeker`（求职者）和 `company`（企业）两种类型

### Jobseeker（求职者表）
- 个人详细信息：姓名、性别、年龄、电话、学历、专业、工作经验等
- 关联用户账号，一对一个关系

### Company（企业表）
- 企业详细信息：公司名称、行业、类型、规模、地址、简介等
- 关联用户账号，一对一个关系

### Job（职位表）
- 职位信息：标题、薪资、城市、经验要求、学历要求等
- 支持线上/线下发布方式
- 关联企业，多对一关系

### Application（申请表）
- 求职者申请职位的记录
- 包含简历、求职信、状态、企业反馈
- 关联求职者和职位，多对多中间表

## 常见问题

### 1. 如何修改数据库配置？
编辑 `config.py` 文件或创建 `.env` 文件，修改对应的数据库连接参数。

### 2. 如何重新初始化数据库？
直接运行 `python seed_data.py`，脚本会先删除所有表再重新创建并插入数据。

### 3. 简历文件保存在哪里？
上传的简历保存在 `uploads/resumes/` 目录下，文件名会自动重命名为时间戳避免冲突。

### 4. 如何修改端口？
在 `app.py` 最后一行修改端口号：
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

### 5. 生产环境部署注意事项
- 关闭调试模式：`debug=False`
- 修改 `SECRET_KEY` 为强随机字符串
- 使用 WSGI 服务器（如 Gunicorn、uWSGI）
- 配置 Nginx 作为反向代理
- 启用 HTTPS

## 开发说明

### 主要路由

| 路由 | 方法 | 说明 | 权限 |
|------|------|------|------|
| `/` | GET | 首页 | 公开 |
| `/login` | GET/POST | 登录 | 公开 |
| `/logout` | GET | 登出 | 登录用户 |
| `/register/jobseeker` | GET/POST | 求职者注册 | 公开 |
| `/register/company` | GET/POST | 企业注册 | 公开 |
| `/jobs` | GET | 职位列表 | 公开 |
| `/job/<id>` | GET | 职位详情 | 公开 |
| `/companies` | GET | 公司列表 | 公开 |
| `/company/<id>` | GET | 公司详情 | 公开 |
| `/job/<id>/apply` | GET/POST | 申请职位 | 求职者 |
| `/jobseeker/dashboard` | GET | 求职者仪表盘 | 求职者 |
| `/jobseeker/profile` | GET/POST | 个人资料 | 求职者 |
| `/company/dashboard` | GET | 企业仪表盘 | 企业 |
| `/company/profile` | GET/POST | 企业信息 | 企业 |
| `/company/job/new` | GET/POST | 发布职位 | 企业 |
| `/company/job/<id>/edit` | GET/POST | 编辑职位 | 企业 |
| `/company/job/<id>/delete` | POST | 删除职位 | 企业 |
| `/company/application/<id>` | GET/POST | 审阅申请 | 企业 |

### 自定义样式
项目使用 Bootstrap 5.3 作为基础样式，自定义样式在 `static/css/style.css` 中。
主色调为绿色（`#00b38a`），参考拉勾网的品牌色。

## License

MIT License
