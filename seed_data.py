from app import app
from models import db, User, Jobseeker, Company, Job, Application


def seed_database():
    with app.app_context():
        db.drop_all()
        db.create_all()
        print('数据库表已创建')

        jobseeker1 = User(user_type='jobseeker', email='zhangsan@example.com')
        jobseeker1.set_password('123456')
        js1 = Jobseeker(
            name='张三',
            gender='男',
            age=26,
            phone='13800138001',
            education='本科',
            major='计算机科学与技术',
            experience='3-5年',
            expected_salary='15-25K',
            expected_position='高级Python开发工程师',
            city='北京',
            skills='Python, Django, Flask, MySQL, Redis, Docker',
            self_intro='5年Python开发经验，擅长Web后端开发和微服务架构设计。具有良好的团队协作能力和问题解决能力。'
        )
        jobseeker1.jobseeker = js1

        jobseeker2 = User(user_type='jobseeker', email='lisi@example.com')
        jobseeker2.set_password('123456')
        js2 = Jobseeker(
            name='李四',
            gender='女',
            age=24,
            phone='13800138002',
            education='硕士',
            major='软件工程',
            experience='1-3年',
            expected_salary='12-18K',
            expected_position='Java开发工程师',
            city='上海',
            skills='Java, Spring Boot, MySQL, Redis, Vue.js',
            self_intro='硕士毕业于985高校，2年Java后端开发经验，熟悉Spring全家桶，热爱技术，学习能力强。'
        )
        jobseeker2.jobseeker = js2

        jobseeker3 = User(user_type='jobseeker', email='wangwu@example.com')
        jobseeker3.set_password('123456')
        js3 = Jobseeker(
            name='王五',
            gender='男',
            age=23,
            phone='13800138003',
            education='本科',
            major='数据科学与大数据技术',
            experience='应届生',
            expected_salary='8-12K',
            expected_position='数据分析师',
            city='深圳',
            skills='Python, SQL, Excel, Tableau, 机器学习基础',
            self_intro='应届毕业生，在校期间成绩优异，有多个数据分析项目经验，熟悉Python和SQL。'
        )
        jobseeker3.jobseeker = js3

        jobseeker4 = User(user_type='jobseeker', email='zhaoliu@example.com')
        jobseeker4.set_password('123456')
        js4 = Jobseeker(
            name='赵六',
            gender='男',
            age=28,
            phone='13800138004',
            education='本科',
            major='信息工程',
            experience='5-10年',
            expected_salary='25-35K',
            expected_position='前端架构师',
            city='杭州',
            skills='React, Vue, TypeScript, Node.js, Webpack, 微前端',
            self_intro='8年前端开发经验，3年团队管理经验，精通React和Vue生态，有大型项目架构经验。'
        )
        jobseeker4.jobseeker = js4

        jobseeker5 = User(user_type='jobseeker', email='sunqi@example.com')
        jobseeker5.set_password('123456')
        js5 = Jobseeker(
            name='孙七',
            gender='女',
            age=25,
            phone='13800138005',
            education='本科',
            major='市场营销',
            experience='1-3年',
            expected_salary='10-15K',
            expected_position='产品经理',
            city='广州',
            skills='产品设计, Axure, 需求分析, 数据分析, 项目管理',
            self_intro='2年互联网产品经验，完整参与过2个C端产品从0到1的过程，热爱产品工作。'
        )
        jobseeker5.jobseeker = js5

        db.session.add_all([jobseeker1, jobseeker2, jobseeker3, jobseeker4, jobseeker5])

        company1 = User(user_type='company', email='hr@alibaba.com')
        company1.set_password('123456')
        c1 = Company(
            name='阿里巴巴集团',
            industry='互联网/IT',
            company_type='上市公司',
            size='10000人以上',
            city='杭州',
            address='浙江省杭州市余杭区文一西路969号',
            phone='0571-85022088',
            website='https://www.alibaba.com',
            description='阿里巴巴集团经营多项业务，另外也从关联公司的业务和服务中取得经营商业生态系统上的支援。业务和关联公司的业务包括：淘宝网、天猫、聚划算、全球速卖通、阿里巴巴国际交易市场、1688、阿里妈妈、阿里云、蚂蚁集团、菜鸟网络、达摩院等。',
            verified=True
        )
        company1.company = c1

        company2 = User(user_type='company', email='hr@tencent.com')
        company2.set_password('123456')
        c2 = Company(
            name='腾讯科技',
            industry='互联网/IT',
            company_type='上市公司',
            size='10000人以上',
            city='深圳',
            address='广东省深圳市南山区科技园',
            phone='0755-86013388',
            website='https://www.tencent.com',
            description='腾讯是一家世界领先的互联网科技公司，用创新的产品和服务提升全球各地人们的生活品质。腾讯成立于1998年，总部位于中国深圳。公司一直秉承科技向善的宗旨。',
            verified=True
        )
        company2.company = c2

        company3 = User(user_type='company', email='hr@bytedance.com')
        company3.set_password('123456')
        c3 = Company(
            name='字节跳动',
            industry='互联网/IT',
            company_type='民企',
            size='10000人以上',
            city='北京',
            address='北京市海淀区知春路甲48号',
            phone='010-88889999',
            website='https://www.bytedance.com',
            description='字节跳动成立于2012年3月，是最早将人工智能应用于移动互联网场景的科技企业之一。公司以建设"全球创作与交流平台"为愿景，打造了多个知名产品，如今日头条、抖音、TikTok等。',
            verified=True
        )
        company3.company = c3

        company4 = User(user_type='company', email='hr@meituan.com')
        company4.set_password('123456')
        c4 = Company(
            name='美团点评',
            industry='互联网/IT',
            company_type='上市公司',
            size='10000人以上',
            city='北京',
            address='北京市朝阳区望京西街6号',
            phone='010-77778888',
            website='https://www.meituan.com',
            description='美团是一家科技零售公司。美团以"零售+科技"的战略践行"帮大家吃得更好，生活更好"的公司使命。 自2010年3月成立以来，美团持续推动服务零售和商品零售在需求侧和供给侧的数字化升级。',
            verified=True
        )
        company4.company = c4

        company5 = User(user_type='company', email='hr@xiaomi.com')
        company5.set_password('123456')
        c5 = Company(
            name='小米科技',
            industry='互联网/IT',
            company_type='上市公司',
            size='10000人以上',
            city='北京',
            address='北京市海淀区清河中街68号',
            phone='010-66667777',
            website='https://www.mi.com',
            description='小米是一家以智能手机、智能硬件和IoT平台为核心的消费电子及智能制造公司。小米的愿景是让全球每个人都能享受科技带来的美好生活。',
            verified=True
        )
        company5.company = c5

        company6 = User(user_type='company', email='hr@jd.com')
        company6.set_password('123456')
        c6 = Company(
            name='京东集团',
            industry='互联网/IT',
            company_type='上市公司',
            size='10000人以上',
            city='北京',
            address='北京市亦庄经济技术开发区',
            phone='010-55556666',
            website='https://www.jd.com',
            description='京东是中国最大的自营式电商企业，业务涵盖零售、数字科技、物流、健康、保险、物流地产、云计算、AI和海外等领域。',
            verified=True
        )
        company6.company = c6

        company7 = User(user_type='company', email='hr@netease.com')
        company7.set_password('123456')
        c7 = Company(
            name='网易公司',
            industry='互联网/IT',
            company_type='上市公司',
            size='1000-9999人',
            city='杭州',
            address='浙江省杭州市滨江区网易大厦',
            phone='0571-89852163',
            website='https://www.163.com',
            description='网易是中国领先的互联网技术公司，在开发互联网应用、服务及其它技术方面，网易始终保持国内业界的领先地位。业务包括游戏、教育、音乐、电商、传媒等。',
            verified=True
        )
        company7.company = c7

        company8 = User(user_type='company', email='hr@pinduoduo.com')
        company8.set_password('123456')
        c8 = Company(
            name='拼多多',
            industry='互联网/IT',
            company_type='上市公司',
            size='1000-9999人',
            city='上海',
            address='上海市长宁区娄山关路533号',
            phone='021-44445555',
            website='https://www.pinduoduo.com',
            description='拼多多是国内移动互联网的主流电子商务应用产品，专注于C2M拼团购物的第三方社交电商平台，成立于2015年9月。',
            verified=True
        )
        company8.company = c8

        company9 = User(user_type='company', email='hr@startup.com')
        company9.set_password('123456')
        c9 = Company(
            name='智创科技',
            industry='互联网/IT',
            company_type='创业公司',
            size='20-99人',
            city='北京',
            address='北京市海淀区中关村创业大街',
            phone='010-33334444',
            website='https://www.zhichuang.com',
            description='智创科技是一家专注于企业服务的创业公司，致力于用AI技术赋能传统企业数字化转型。公司团队成员均来自一线互联网公司，技术实力雄厚。',
            verified=False
        )
        company9.company = c9

        db.session.add_all([company1, company2, company3, company4, company5, company6, company7, company8, company9])
        db.session.flush()

        jobs_data = [
            (c1.id, '高级Python开发工程师', 20, 40, '月薪', '杭州', '余杭区', '3-5年', '本科', '全职', '线上', '技术部',
             '1. 负责公司核心业务系统的设计与开发；\n2. 参与系统架构设计和性能优化；\n3. 与产品、前端团队紧密配合，推动项目落地；\n4. 研究新技术，提升团队技术水平。',
             '1. 本科及以上学历，3年以上Python开发经验；\n2. 熟悉Django或Flask框架；\n3. 熟悉MySQL、Redis等数据库；\n4. 有大型分布式系统开发经验优先；\n5. 良好的沟通能力和团队协作精神。',
             '1. 六险一金，15薪；\n2. 年终奖金，股票期权；\n3. 免费三餐，健身房；\n4. 年度旅游，团建活动。',
             '杭州市余杭区文一西路969号', '李经理', '0571-85022088', 'hr@alibaba.com', 156),

            (c1.id, 'Java后端开发专家', 30, 50, '月薪', '杭州', '余杭区', '5-10年', '本科', '全职', '线上', '技术部',
             '1. 负责电商平台核心模块的架构设计与开发；\n2. 主导技术难点攻关，解决系统性能瓶颈；\n3. 指导初级工程师，提升团队整体技术能力；\n4. 参与技术选型和架构评审。',
             '1. 本科及以上学历，5年以上Java开发经验；\n2. 精通Spring Boot、Spring Cloud等框架；\n3. 熟悉分布式系统设计，有高并发系统开发经验；\n4. 熟悉MySQL、MongoDB、Redis等存储技术；\n5. 有电商平台开发经验优先。',
             '1. 六险一金，16薪；\n2. 丰厚年终奖，股票期权；\n3. 免费三餐，免费班车；\n4. 弹性工作，带薪年假15天。',
             '杭州市余杭区文一西路969号', '王经理', '0571-85022089', 'hr-tech@alibaba.com', 203),

            (c2.id, '高级前端开发工程师', 25, 45, '月薪', '深圳', '南山区', '3-5年', '本科', '全职', '线上', '微信事业群',
             '1. 负责微信小程序及H5页面的开发与维护；\n2. 参与前端架构设计，制定开发规范；\n3. 优化用户体验，提升页面性能；\n4. 研究前沿技术，推动技术创新。',
             '1. 本科及以上学历，3年以上前端开发经验；\n2. 精通JavaScript、TypeScript；\n3. 熟悉React或Vue框架；\n4. 有小程序开发经验优先；\n5. 良好的编码习惯和文档能力。',
             '1. 六险一金，14薪；\n2. 年终奖金，股票激励；\n3. 免费早餐晚餐；\n4. 年度体检，商业保险。',
             '深圳市南山区科技园腾讯大厦', '张总监', '0755-86013388', 'hr@tencent.com', 178),

            (c2.id, '游戏策划', 15, 30, '月薪', '深圳', '南山区', '1-3年', '本科', '全职', '线下', '互娱事业群',
             '1. 负责游戏系统设计和玩法规划；\n2. 撰写策划文档，协调美术和开发团队；\n3. 分析游戏数据，持续优化游戏体验；\n4. 关注行业动态，研究竞品。',
             '1. 本科及以上学历，2年以上游戏策划经验；\n2. 热爱游戏，有丰富的游戏经验；\n3. 良好的逻辑思维和创新能力；\n4. 熟悉游戏开发流程；\n5. 有上线项目经验优先。',
             '1. 六险一金，14薪；\n2. 项目奖金，游戏福利；\n3. 健身房，游戏室；\n4. 团建活动，节日福利。',
             '深圳市南山区科技园腾讯大厦', '刘主管', '0755-86013389', 'hr-game@tencent.com', 134),

            (c3.id, '算法工程师', 30, 60, '月薪', '北京', '海淀区', '3-5年', '硕士', '全职', '线上', '算法部',
             '1. 负责推荐算法的研发与优化；\n2. 分析用户行为数据，构建用户画像；\n3. 参与机器学习平台的建设；\n4. 跟踪前沿算法，落地业务场景。',
             '1. 硕士及以上学历，计算机、数学等相关专业；\n2. 3年以上算法开发经验；\n3. 精通Python，熟悉TensorFlow或PyTorch；\n4. 有推荐系统、广告算法经验优先；\n5. 良好的数学基础和问题分析能力。',
             '1. 六险一金，15薪；\n2. 丰厚年终奖，期权激励；\n3. 免费三餐下午茶；\n4. 弹性工作，结果导向。',
             '北京市海淀区知春路甲48号', '陈总监', '010-88889999', 'hr-ai@bytedance.com', 267),

            (c3.id, '产品经理', 20, 40, '月薪', '北京', '海淀区', '3-5年', '本科', '全职', '线上', '抖音产品部',
             '1. 负责抖音短视频产品的功能规划与设计；\n2. 分析用户需求，输出产品方案；\n3. 协调研发、设计、运营团队，推动项目落地；\n4. 跟踪数据效果，持续迭代优化。',
             '1. 本科及以上学历，3年以上互联网产品经验；\n2. 有短视频或社交产品经验优先；\n3. 优秀的数据分析能力；\n4. 良好的沟通协调能力；\n5. 对C端产品有深刻理解。',
             '1. 六险一金，15薪；\n2. 年终奖金，股票期权；\n3. 免费三餐，下午茶；\n4. 健身房，按摩室。',
             '北京市海淀区知春路甲48号', '周经理', '010-88889998', 'hr-pm@bytedance.com', 189),

            (c3.id, 'iOS开发工程师', 25, 45, '月薪', '北京', '海淀区', '3-5年', '本科', '全职', '线上', '客户端部',
             '1. 负责iOS客户端的开发与维护；\n2. 参与客户端架构设计；\n3. 优化App性能和用户体验；\n4. 编写技术文档，分享技术经验。',
             '1. 本科及以上学历，3年以上iOS开发经验；\n2. 精通Objective-C或Swift；\n3. 熟悉iOS系统原理和常见框架；\n4. 有性能优化经验优先；\n5. 良好的编码习惯。',
             '1. 六险一金，15薪；\n2. 年终奖金，期权；\n3. 免费三餐；\n4. 设备补贴，技术培训。',
             '北京市海淀区知春路甲48号', '吴经理', '010-88889997', 'hr-ios@bytedance.com', 145),

            (c4.id, '后端开发工程师', 18, 35, '月薪', '北京', '朝阳区', '1-3年', '本科', '全职', '线上', '外卖事业部',
             '1. 参与外卖平台后端服务的开发；\n2. 负责订单系统、支付系统的功能开发；\n3. 编写单元测试，保证代码质量；\n4. 参与线上问题排查。',
             '1. 本科及以上学历，1年以上后端开发经验；\n2. 熟悉Java或Go语言；\n3. 了解MySQL、Redis等数据库；\n4. 有微服务开发经验优先；\n5. 良好的学习能力。',
             '1. 六险一金，13薪；\n2. 年终奖金；\n3. 免费三餐，住宿补贴；\n4. 员工折扣，节日福利。',
             '北京市朝阳区望京西街6号', '郑主管', '010-77778888', 'hr@meituan.com', 112),

            (c4.id, '数据分析师', 15, 25, '月薪', '北京', '朝阳区', '1-3年', '本科', '全职', '线下', '数据中心',
             '1. 负责业务数据的统计与分析；\n2. 搭建数据报表，监控业务指标；\n3. 分析用户行为，输出洞察报告；\n4. 配合业务团队，提供数据支持。',
             '1. 本科及以上学历，统计学、数学等相关专业优先；\n2. 1年以上数据分析经验；\n3. 熟练使用SQL，熟悉Python或R；\n4. 熟悉Tableau等BI工具；\n5. 良好的沟通表达能力。',
             '1. 六险一金，13薪；\n2. 绩效奖金；\n3. 免费三餐；\n4. 年度体检，培训机会。',
             '北京市朝阳区望京西街6号', '冯经理', '010-77778887', 'hr-data@meituan.com', 98),

            (c5.id, 'Android开发工程师', 20, 38, '月薪', '北京', '海淀区', '3-5年', '本科', '全职', '线上', '手机部',
             '1. 负责小米商城App的Android端开发；\n2. 参与技术方案设计和评审；\n3. 持续优化App的性能和稳定性；\n4. 研究新技术，提升开发效率。',
             '1. 本科及以上学历，3年以上Android开发经验；\n2. 精通Java/Kotlin，熟悉Android SDK；\n3. 熟悉常用的开源框架；\n4. 有商城类App开发经验优先；\n5. 良好的问题排查能力。',
             '1. 六险一金，14薪；\n2. 年终奖金，员工折扣；\n3. 免费午餐；\n4. 节日礼品，团建活动。',
             '北京市海淀区清河中街68号', '陈主管', '010-66667777', 'hr-android@xiaomi.com', 136),

            (c5.id, '测试开发工程师', 15, 30, '月薪', '北京', '海淀区', '1-3年', '本科', '全职', '线上', '质量部',
             '1. 负责公司产品的测试工作；\n2. 设计测试用例，执行测试任务；\n3. 开发自动化测试工具和脚本；\n4. 跟踪管理产品缺陷。',
             '1. 本科及以上学历，1年以上测试经验；\n2. 熟悉软件测试理论和方法；\n3. 会使用至少一种编程语言；\n4. 有自动化测试经验优先；\n5. 细心负责，良好的沟通能力。',
             '1. 六险一金，13薪；\n2. 绩效奖金；\n3. 免费午餐；\n4. 员工折扣购手机。',
             '北京市海淀区清河中街68号', '褚经理', '010-66667776', 'hr-test@xiaomi.com', 87),

            (c6.id, '物流系统开发工程师', 22, 42, '月薪', '北京', '大兴区', '3-5年', '本科', '全职', '线下', '物流技术部',
             '1. 负责京东物流系统的开发与维护；\n2. 设计和实现仓储管理相关功能；\n3. 优化系统性能，支持高并发场景；\n4. 参与技术方案评审。',
             '1. 本科及以上学历，3年以上Java开发经验；\n2. 熟悉Spring全家桶，有微服务经验；\n3. 熟悉MySQL、Redis、MQ等中间件；\n4. 有物流或供应链系统经验优先；\n5. 能接受偶尔出差。',
             '1. 六险一金，14薪；\n2. 年终奖金，股票激励；\n3. 员工折扣，免费物流；\n4. 提供住宿或住房补贴。',
             '北京市亦庄经济技术开发区', '卫经理', '010-55556666', 'hr-logistics@jd.com', 105),

            (c7.id, '游戏开发工程师', 25, 45, '月薪', '杭州', '滨江区', '3-5年', '本科', '全职', '线上', '游戏事业部',
             '1. 负责网易游戏的客户端/服务端开发；\n2. 实现游戏核心玩法和功能；\n3. 与策划、美术团队紧密配合；\n4. 优化游戏性能，提升用户体验。',
             '1. 本科及以上学历，3年以上游戏开发经验；\n2. 熟悉Unity或Unreal引擎；\n3. 精通C++或C#；\n4. 有完整上线项目经验优先；\n5. 热爱游戏，熟悉游戏开发流程。',
             '1. 六险一金，16薪；\n2. 项目奖金，游戏内福利；\n3. 健身房，游泳池；\n4. 免费三餐，宿舍补贴。',
             '杭州市滨江区网易大厦', '蒋总监', '0571-89852163', 'hr-game@netease.com', 167),

            (c7.id, '云音乐产品运营', 12, 22, '月薪', '杭州', '滨江区', '1-3年', '本科', '全职', '线下', '云音乐事业部',
             '1. 负责网易云音乐的内容运营；\n2. 策划运营活动，提升用户活跃度；\n3. 分析运营数据，优化运营策略；\n4. 拓展音乐人合作。',
             '1. 本科及以上学历，1年以上互联网运营经验；\n2. 热爱音乐，熟悉网易云音乐；\n3. 良好的文案撰写能力；\n4. 有运营活动策划经验；\n5. 数据敏感度高。',
             '1. 六险一金，13薪；\n2. 绩效奖金；\n3. 免费午餐，下午茶；\n4. 音乐会门票，音乐人周边。',
             '杭州市滨江区网易大厦', '沈经理', '0571-89852164', 'hr-music@netease.com', 95),

            (c8.id, '增长黑客', 20, 40, '月薪', '上海', '长宁区', '3-5年', '本科', '全职', '线上', '增长部',
             '1. 负责用户增长策略的制定与执行；\n2. 通过数据分析找到增长机会；\n3. 设计并执行A/B测试；\n4. 优化转化漏斗，提升用户留存。',
             '1. 本科及以上学历，3年以上增长相关经验；\n2. 优秀的数据分析能力；\n3. 熟悉用户增长方法论；\n4. 有电商或社交产品增长经验优先；\n5. 良好的跨部门沟通能力。',
             '1. 六险一金，15薪；\n2. 增长奖金，期权；\n3. 免费三餐；\n4. 1对1导师制。',
             '上海市长宁区娄山关路533号', '韩总监', '021-44445555', 'hr-growth@pinduoduo.com', 142),

            (c9.id, '全栈开发工程师', 15, 25, '月薪', '北京', '海淀区', '1-3年', '本科', '全职', '线上', '研发部',
             '1. 负责公司SaaS产品的前后端开发；\n2. 独立完成功能模块的设计与实现；\n3. 参与产品需求讨论，提出技术建议；\n4. 维护系统稳定运行。',
             '1. 本科及以上学历，1年以上开发经验；\n2. 熟悉前端技术栈（React/Vue + TypeScript）；\n3. 熟悉后端技术栈（Node.js/Python/Go任选）；\n4. 了解MySQL和Redis；\n5. 学习能力强，愿意承担责任。',
             '1. 五险一金，13薪；\n2. 期权激励；\n3. 弹性工作，不打卡；\n4. 技术分享，成长空间大。',
             '北京市海淀区中关村创业大街', '杨经理', '010-33334444', 'hr@startup.com', 78),

            (c9.id, 'UI/UX设计师', 12, 20, '月薪', '北京', '海淀区', '1-3年', '本科', '全职', '线下', '设计部',
             '1. 负责公司产品的UI设计和交互设计；\n2. 制定设计规范，维护设计系统；\n3. 与产品和开发团队紧密协作；\n4. 持续优化用户体验。',
             '1. 本科及以上学历，设计相关专业；\n2. 1年以上UI设计经验，有完整作品集；\n3. 熟练使用Figma、Sketch等设计工具；\n4. 了解前端实现，有动效设计能力优先；\n5. 对B端产品设计有经验优先。',
             '1. 五险一金，13薪；\n2. 期权激励；\n3. 弹性工作；\n4. 设计培训，参加行业会议机会。',
             '北京市海淀区中关村创业大街', '朱总监', '010-33334443', 'hr-design@startup.com', 65),
        ]

        for job_data in jobs_data:
            job = Job(
                company_id=job_data[0],
                title=job_data[1],
                salary_min=job_data[2],
                salary_max=job_data[3],
                salary_type=job_data[4],
                city=job_data[5],
                district=job_data[6],
                experience=job_data[7],
                education=job_data[8],
                job_type=job_data[9],
                publish_type=job_data[10],
                department=job_data[11],
                description=job_data[12],
                requirements=job_data[13],
                benefits=job_data[14],
                address=job_data[15],
                contact_name=job_data[16],
                contact_phone=job_data[17],
                contact_email=job_data[18],
                views=job_data[19]
            )
            db.session.add(job)

        db.session.flush()

        applications_data = [
            (js1.id, 1, '我有5年Python开发经验，非常适合这个职位。', '待审阅'),
            (js1.id, 5, '对算法岗位很感兴趣，希望能有机会面试。', '已查看'),
            (js2.id, 2, 'Java开发经验丰富，熟悉Spring全家桶。', '面试邀请'),
            (js2.id, 7, '有iOS开发经验，想尝试转iOS方向。', '不合适'),
            (js3.id, 9, '数据分析专业应届生，学习能力强。', '待审阅'),
            (js3.id, 11, '测试岗位也很感兴趣，细心负责。', '已查看'),
            (js4.id, 3, '8年前端经验，做过大型项目架构。', '录用'),
            (js4.id, 14, '对游戏开发很感兴趣，想转行做游戏。', '面试邀请'),
            (js5.id, 6, '2年产品经验，做过C端产品。', '待审阅'),
            (js5.id, 16, '有运营经验，想转产品增长方向。', '不合适'),
        ]

        for app_data in applications_data:
            application = Application(
                jobseeker_id=app_data[0],
                job_id=app_data[1],
                cover_letter=app_data[2],
                status=app_data[3]
            )
            db.session.add(application)

        db.session.commit()

        print('=' * 50)
        print('种子数据插入完成！')
        print('=' * 50)
        print('求职者账号（密码均为 123456）：')
        print('  张三 - zhangsan@example.com')
        print('  李四 - lisi@example.com')
        print('  王五 - wangwu@example.com')
        print('  赵六 - zhaoliu@example.com')
        print('  孙七 - sunqi@example.com')
        print('=' * 50)
        print('企业账号（密码均为 123456）：')
        print('  阿里巴巴 - hr@alibaba.com')
        print('  腾讯科技 - hr@tencent.com')
        print('  字节跳动 - hr@bytedance.com')
        print('  美团点评 - hr@meituan.com')
        print('  小米科技 - hr@xiaomi.com')
        print('  京东集团 - hr@jd.com')
        print('  网易公司 - hr@netease.com')
        print('  拼多多 - hr@pinduoduo.com')
        print('  智创科技 - hr@startup.com')
        print('=' * 50)
        print(f'共插入：')
        print(f'  - 求职者用户: 5 个')
        print(f'  - 企业用户: 9 个')
        print(f'  - 职位数据: {len(jobs_data)} 个')
        print(f'  - 申请记录: {len(applications_data)} 条')
        print('=' * 50)


if __name__ == '__main__':
    seed_database()
