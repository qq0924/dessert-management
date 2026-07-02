# -*- coding: utf-8 -*-
"""智慧商品信息管理系统课程设计报告生成器 v2"""
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

doc = Document()
s = doc.sections[0]
s.page_width, s.page_height = Cm(21), Cm(29.7)

sty = doc.styles['Normal']
sty.font.name = 'SimSun'
sty.font.size = Pt(12)
sty.element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

def hd(text, level=1):
    h = doc.add_heading(text, level=level)
    for r in h.runs:
        r.font.name = 'SimHei'
        r._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimHei')

def pg(text, bold=False, align=None, sz=12, fn='SimSun'):
    p = doc.add_paragraph()
    if align: p.alignment = align
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run(text)
    r.font.name = fn; r.font.size = Pt(sz); r.bold = bold
    r._element.rPr.rFonts.set(qn('w:eastAsia'), fn)

# ====== 封面 ======
for _ in range(4): doc.add_paragraph()
pg('桂林航天工业学院', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sz=22, fn='SimHei')
pg('课程设计存档材料', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sz=18, fn='SimHei')
doc.add_paragraph()
INFO = [
    '课程名称：JavaEE编程课程设计', '开课学期：2025—2026学年第二学期',
    '专    业：数据科学与大数据技术', '班    级：2024数据科学与大数据技术3班',
    '姓    名：马椿慧', '学    号：2024100300342',
    '指导老师：唐海涛', '报告日期：2026年07月04日',
]
for x in INFO: pg(x, align=WD_ALIGN_PARAGRAPH.CENTER, sz=14)
doc.add_page_break()

# ====== 任务书 ======
hd('桂林航天工业学院课程设计任务书')
for x in ['设计题目：智慧商品信息管理系统','学生姓名：马椿慧','课程名称：JavaEE编程课程设计',
          '专业班级：2024数据科学与大数据技术3班','地    点：巡天楼612','起止时间：2026.06.30-2026.07.04']:
    pg(x)
pg('一、实训项目名称：智慧商品信息管理系统', bold=True)
pg('二、实训目的与要求：本项目旨在通过一个完整的企业级Web应用开发，串联JavaEE课程所学的全部核心技术点。要求独立完成项目环境搭建、数据库交互、前端动态渲染、安全访问控制、购物车与订单业务、管理后台数据可视化以及高并发缓存优化。最终交付功能完善、界面美观、安全可靠、性能优良的综合信息化系统。')
pg('三、数据库环境准备：在本地MySQL或学院公用数据库中创建smart_shop_mch数据库并执行init.sql脚本。系统包含t_user、t_role、t_user_role、category、product(含is_on_sale字段)、t_cart、t_order共7张核心数据表。')
pg('四、阶段性实训任务：分为五个阶段——阶段一搭建伪单页框架与多环境配置；阶段二打通持久层与数据基础渲染；阶段三动态条件搜索与PageHelper物理分页；阶段四Spring Security认证授权与RBAC动态菜单；阶段五@Cacheable+Redis双层缓存优化。扩展任务包括购物车模块、订单模块、管理控制台ECharts看板、商品详情页Ajax交互、图片文件上传、上下架切换、前端奶油可爱高级风UI重构。')
pg('五、设计进度：06.30前端开发入门 → 07.01数据库设计及后端开发 → 07.02购物车订单+UI重构 → 07.03管理后台+详情页+图片上传 → 07.04全面测试上传GitHub。')
pg('指导教师：唐海涛    教研室主任：袁媛')
pg('2026年06月30日')
doc.add_page_break()

# ====== 报告封面 ======
for _ in range(3): doc.add_paragraph()
pg('本科课程设计报告', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sz=22, fn='SimHei')
doc.add_paragraph()
for x in ['课程名称：JavaEE编程课程设计','开课学期：2025—2026学年第二学期','学    院：理学院',
          '题    目：智慧商品信息管理系统','专业班级：2024数据科学与大数据技术3班',
          '学    号：2024100300342','学生姓名：马椿慧','指导教师：唐海涛','报告日期：2026年07月04日']:
    pg(x, align=WD_ALIGN_PARAGRAPH.CENTER, sz=14)
pg('成绩：                （五级）', align=WD_ALIGN_PARAGRAPH.CENTER, sz=14)
doc.add_page_break()

# ====== 评分标准 ======
hd('课程设计评分标准')
pg('平时（20%）：全勤、学习态度端正、实验认真、积极回答问题——优秀(90-100)；偶有缺勤、回答问题较积极——良好(80-89)；旷课2次以内、实验认真——中(70-79)；旷课2次以上——及格(60-69)；经常旷课——不及格(<60)。')
pg('算法设计（40%）：系统架构涵盖MVC分层、RBAC权限模型、双层缓存策略、购物车去重算法、订单生成流程、文件上传处理等多项核心算法思维。')
pg('课程设计报告（40%）：报告有理有据、演示操作熟练、内容与实际代码严格对应；论文结构合理、格式规范——优秀(90-100)。')
pg('总评：_________')
doc.add_page_break()

# ====== 目录 ======
hd('目  录')
for x in [
    '第1章 引言：背景介绍',
    '第2章 课程设计准备',
    '  2.1 课程设计目的  2.2 课程设计预备知识',
    '  2.3 课程设计软硬件要求  2.4 课程设计流程',
    '第3章 网站前端设计',
    '  3.1 奶油可爱高级风UI设计体系',
    '  3.2 前端技术实现（Thymeleaf+CSS+JavaScript）',
    '第4章 数据库及后端开发',
    '  4.1 数据库设计（7张表完整E-R模型）',
    '  4.2 核心模块开发',
    '  4.3 缓存优化（声明式+Redis分布式双层架构）',
    '第5章 系统测试',
    '  5.1 功能测试  5.2 界面测试',
    '第6章 小结',
]: pg(x)
doc.add_page_break()

# ====================================================================
# 第1章
# ====================================================================
hd('第1章 引言：背景介绍')
pg('在互联网技术高速发展的今天，企业信息化建设已成为提升运营效率和市场竞争力的关键手段。商品信息管理系统作为企业的核心基础设施，承担着商品分类管理、库存监控、价格调整和信息检索等重要职责。')
pg('本课程设计以"智慧商品信息管理系统"为题目，基于Spring Boot 2.7.18框架，整合MyBatis持久层、Thymeleaf模板引擎、Spring Security安全框架、Redis缓存中间件以及ECharts数据可视化图表库，构建了一个功能完备、安全可靠、性能优良、界面美观的企业级Web应用。系统采用Java 17作为开发语言，Maven进行项目管理，MySQL 8.0作为生产数据库（开发环境使用H2内存数据库实现零配置快速启动）。')
pg('本系统具有以下几大特色。第一，实现了基于角色的访问控制（RBAC）：管理员拥有商品增删改查、分类管理、订单管理和管理控制台访问等全部权限，普通用户只能浏览商品、使用购物车和下单。第二，设计了完整的电商业务闭环——从商品浏览、多条件搜索、详情查看，到加入购物车、订单生成、状态追踪，覆盖商品流通的完整链路。第三，引入了is_on_sale上下架机制：管理员可随时切换商品的上架与下架状态，下架商品对普通用户完全不可见。第四，构建了双层缓存架构：声明式缓存（@Cacheable/@CachePut/@CacheEvict注解）针对高频单体查询，Redis分布式缓存针对全部分类列表，同时具备Redis不可用时的ConcurrentHashMap内存缓存自动降级能力。第五，管理后台集成了ECharts数据可视化看板，直观展示总商品数、总订单数、总用户数三大核心指标以及近7天订单量趋势柱状图。第六，前端采用独创的"奶油可爱高级风"设计语言——以奶油白（#FFFDF5）为主色调，蜜桃粉（#FFB6C1）、薰衣草紫（#C3B1E1）和香槟金（#F7E7CE）作为点缀，全局应用Glassmorphism毛玻璃效果（backdrop-filter: blur()），营造出温馨、柔和、高级的视觉体验。')
doc.add_page_break()

# ====================================================================
# 第2章
# ====================================================================
hd('第2章 课程设计准备')
hd('2.1 课程设计目的', 2)
for x in [
    '（1）深入理解Spring Boot自动配置原理和起步依赖机制，掌握多环境配置（application-dev.yml/H2和application-prd.yml/MySQL）的实战应用；',
    '（2）掌握Thymeleaf模板引擎与Spring Security安全标签库的集成使用，包括th:each循环、th:if条件、th:text文本、th:src图片、th:classappend动态样式以及sec:authorize权限控制等核心属性；',
    '（3）掌握MyBatis的XML映射方式编写多表LEFT JOIN联查和动态SQL（<where>、<if test>标签），理解resultMap结果映射与map-underscore-to-camel-case自动驼峰转换的原理；',
    '（4）掌握Spring Security从数据库加载用户与角色信息（自定义UserDetailsService）并配置URL级权限拦截的完整实现；',
    '（5）掌握Redis在Web应用中的实际应用——声明式Spring Cache注解和编程式RedisTemplate两种缓存模式的适用场景和实现差异，以及Redis不可用时的优雅降级方案；',
    '（6）掌握PageHelper物理分页插件的使用和前端分页控件的联动设计；',
    '（7）掌握MultipartFile文件上传的处理流程，以及Fetch API实现Ajax异步交互（@ResponseBody返回JSON）的前后端协作方式；',
    '（8）掌握ECharts图表库的数据注入（Thymeleaf JavaScript Inline）和动态异步加载技术；',
    '（9）培养独立完成企业级Web应用全栈开发的能力和工程化思维。',
]: pg(x)

hd('2.2 课程设计预备知识', 2)
pg('（1）Java编程语言：面向对象（封装、继承、多态）、集合框架（List/Map/Set）、Lambda表达式与Stream流式操作、注解的定义与使用。')
pg('（2）数据库基础：MySQL的CREATE TABLE/INSERT/SELECT/UPDATE/DELETE语句、LEFT JOIN多表联查、INDEX索引创建、聚合函数（COUNT/SUM）等。')
pg('（3）Web开发基础：HTTP协议（GET/POST方法、302重定向、403禁止访问）、HTML标签与属性、CSS布局（Flexbox弹性布局、Grid网格布局、@media响应式查询）、JavaScript DOM操作与Fetch API异步请求。')
pg('（4）Maven项目管理：pom.xml依赖配置、插件管理、多环境Profile切换。')
pg('（5）Git版本控制：git init/add/commit/log/push等基本操作流程。')

hd('2.3 课程设计软硬件要求', 2)
pg('硬件要求：PC机（Intel Core i5及以上处理器、8GB及以上内存、256GB及以上固态硬盘）。')
pg('软件要求：Windows 10/11 64位系统；JDK 17；IntelliJ IDEA 2023.1+；MySQL 8.0+；Redis 6.0+（可选，不可用时自动降级）；Maven 3.8+；Git。')

hd('2.4 课程设计流程', 2)
pg('本次课程设计严格遵循软件工程标准开发流程，按照需求分析→环境搭建→数据库设计→后端开发→前端开发→安全集成→缓存优化→功能扩展→UI美化→系统测试的顺序推进。首先明确系统需实现的全部功能模块和技术选型；然后使用Maven搭建Spring Boot项目骨架，配置两个环境Profile；之后设计7张数据库表的ER模型并编写init.sql和data.sql初始化脚本；接着按照Controller→Service→Mapper三层架构依次完成各功能模块的编码；同时编写12个Thymeleaf模板页面；集成Spring Security实现认证授权后，加入Redis双层缓存优化；在核心功能稳定后，扩展开发购物车与订单模块、管理后台看板与订单管理、商品详情页和图片上传功能；最后对前端CSS进行整体重构——从深蓝商务风升级为奶油可爱高级风，全局应用Glassmorphism毛玻璃效果；完成后进行7大类功能测试和3种浏览器的界面兼容性测试。')
doc.add_page_break()

# ====================================================================
# 第3章
# ====================================================================
hd('第3章 网站前端设计')
hd('3.1 奶油可爱高级风UI设计体系', 2)
pg('本系统CSS文件（style.css，共1345行）定义了一套完整的设计令牌（Design Token）体系，通过CSS自定义属性（:root变量）管理全局样式。配色方面，定义了四大主色调——奶油白（--cream: #FFFDF5）、蜜桃粉（--peach: #FFB6C1）、薰衣草紫（--lavender: #C3B1E1）和香槟金（--champagne: #F7E7CE），以及深色变体和浅色变体。文字色采用暖灰紫色系（--text-primary: #4A3F4F / --text-secondary: #8B7E90），避免纯黑带来的生硬感。')
pg('质感方面，全局运用了Glassmorphism毛玻璃效果，核心实现方式为三层叠加：半透明背景（--glass-bg: rgba(255,253,245,0.65)）、背景模糊（backdrop-filter: blur(20px) saturate(180%)）和细腻的蜜桃粉色边框（--glass-border: rgba(255,182,193,0.35)），辅以薰衣草紫色系阴影（--shadow-float、--shadow-card、--shadow-modal三个层级）。所有卡片、导航栏、侧边栏、表单容器、弹窗、按钮均应用了此效果。页面body背景采用四色柔和渐变，并通过::before伪元素叠加三个装饰性径向渐变圆点（蜜桃粉、薰衣草紫、香槟金），增强了页面的层次感和趣味性。')
pg('交互设计方面，按钮使用了cubic-bezier(0.34,1.56,0.64,1)弹性缩放曲线，悬停时scale(1.06)放大并伴随阴影增强；卡片悬停时translateY(-8px)向上浮动；菜单项悬停有translateX(4px)右滑动画；Header LOGO图标有softBounce无限上下弹跳动画。登录页面通过::before伪元素放置了浮动emoji泡泡装饰的25秒循环动画。字体使用系统圆体优先方案（--font-title: PingFang SC / HarmonyOS Sans SC / Microsoft YaHei UI）。')
pg('管理后台部分在保持整体风格一致的基础上，采用更深的文字色和浅色背景确保数据清晰可读。统计卡片（.stats-grid）采用Grid网格布局配合毛玻璃质感，图表容器（.chart-card）同样使用毛玻璃背景。ECharts柱状图使用蜜桃粉到薰衣草紫的LinearGradient渐变填充。')

hd('3.2 前端技术实现（Thymeleaf+CSS+JavaScript）', 2)
pg('系统包含12个Thymeleaf模板页面，全部位于templates目录下。主框架页Index.html采用iframe伪单页架构，外层由顶部Header导航栏（sticky定位，62px，毛玻璃）、左侧Sidebar菜单栏（220px，毛玻璃）和右侧Content内容区（flex:1，iframe加载子页面）三部分组成。侧边栏使用sec:authorize="hasAuthority(\'ROLE_admin\')"控制管理员专属入口的显隐：普通用户仅见首页/商品管理/我的购物车三个入口，管理员额外可见分类管理/管理控制台/订单管理三个入口。')
pg('商品列表页（dessert/list.html）实现了完整的数据展示与交互。顶部搜索栏包含keyword文本输入、categoryId分类下拉选择、minPrice/maxPrice价格区间输入，使用GET表单提交保留查询参数到URL。商品数据通过th:each循环渲染为表格行，每行包含商品缩略图（52×52px，class="list-thumb"，onerror事件自动降级显示占位符）、ID、名称、分类标签、蜜桃粉色价格、发布日期和操作按钮列。操作列对所有用户显示详情按钮（跳转/dessert/detail/{id}）；管理员额外显示编辑、上下架（th:classappend根据p.onSale动态切换样式）和删除按钮。分页控件包含首页/上一页/数字页码/尾页按钮。')
pg('商品详情页（dessert/detail.html）采用左右分栏Flexbox卡片布局。左侧为大图展示区（class="detail-image"），若product.photoUrl非空则渲染img标签（class="detail-img-real"，绝对定位+object-fit:cover填充），onerror失败时自动切换占位；若photoUrl为空则直接显示占位。右侧信息区依次展示商品名称（26px加粗圆体）、分类标签+上架状态、大号价格数字（蜜桃粉色）、商品描述和发布日期。底部为交互操作区：数量±选择器+加入购物车按钮。点击按钮后通过JavaScript Fetch API发送POST请求到/cart/addAjax（参数productId和quantity），后端@ResponseBody返回JSON（success/message/cartCount字段），前端根据success显示相应提示。')
pg('购物车页面（cart/list.html）展示当前登录用户的所有购物车商品。每行包含56×56px商品缩略图、名称、单价、数量±按钮（POST /cart/update）、小计金额、删除按钮（GET /cart/remove/{id}）。底部为cart-summary结算栏：显示商品种类数和合计总金额（Thymeleaf聚合计算）。提供清空购物车（/cart/clear）和立即结算（POST /cart/checkout）两个操作按钮。结算时OrderService.createOrder()遍历购物车项累加subtotal得出总金额，生成ORD+时间戳+UUID前6位的唯一订单号，在@Transactional事务中插入订单并清空购物车。')
pg('商品添加/编辑页（dessert/add.html）通过product是否为null动态切换表单action和按钮文字。表单enctype设multipart/form-data支持文件上传。图片区域提供两种输入方式：点击虚线框或拖拽图片到上传区域（支持JPG/PNG/GIF/WebP），选中后FileReader即时预览；底部提供URL备用文本框。后端DessertController的resolvePhotoUrl()方法处理优先级逻辑——文件上传优先（MultipartFile→UUID生成唯一文件名→保存到static/img/→返回/img/xxx.jpg路径），否则使用手动输入的URL，两者皆空时（编辑场景）保留原有图片URL不变。')
pg('管理控制台看板（admin/dashboard.html）顶部使用.stats-grid三列Grid布局展示统计卡片——总商品数、总订单数、总用户数，数据通过Model注入。下方图表区域使用ECharts渲染近7天订单量趋势柱状图，ECharts库通过动态创建script元素从国内BootCDN异步加载，使用Thymeleaf JavaScript Inline语法将后端Java List数据注入图表配置。柱体采用蜜桃粉到薰衣草紫的vertical LinearGradient渐变色。订单管理页（admin/order/list.html）以表格展示全部订单，每条订单右侧提供状态下拉选择框（待付款/已发货/已完成）和更新按钮，POST提交到/admin/order/status修改状态。')
pg('登录页（Login.html）采用居中毛玻璃卡片布局，背景叠加浮动emoji泡泡动画。注册页（Register.html）增加了确认密码字段。403禁止访问页（error/403.html）使用温柔的粉色系设计。')
doc.add_page_break()

# ====================================================================
# 第4章
# ====================================================================
hd('第4章 数据库及后端开发')
hd('4.1 数据库设计（7张表完整E-R模型）', 2)
pg('系统数据库名为smart_shop_mch，使用MySQL 8.0数据库。字符集统一采用utf8mb4。通过application-dev.yml配置H2内存数据库实现开发环境零配置启动，application-prd.yml配置学院服务器MySQL用于生产环境，Spring Boot通过spring.profiles.active实现环境自动切换。系统共设计7张核心数据表：')
pg('（1）t_user（用户表）：id（主键自增）、username（VARCHAR(200)登录账号）、password（VARCHAR(200)密码，{noop}前缀明文）、active（INT(1) DEFAULT 1启用标志）。预置admin和bob两个用户。')
pg('（2）t_role（角色表）：id（主键）、role（VARCHAR(200)角色名）。预置ROLE_admin和ROLE_normal。')
pg('（3）t_user_role（用户角色关联表）：id（主键）、user_id、role_id。admin关联ROLE_admin，bob关联ROLE_normal。')
pg('（4）category（商品分类表）：id（主键）、name（VARCHAR(100)）、descp（VARCHAR(500)）。预置数码电子、图书教材、生活居家三个分类。')
pg('（5）product（商品详情表）：id（主键）、name、photo_url、price（DOUBLE）、descp、release_date（DATE）、cat_id（外键）、is_on_sale（TINYINT(1) DEFAULT 1上下架标志）。预置5个示例商品。is_on_sale字段使管理员可通过下架按钮隐藏商品而不删除数据，前台仅返回is_on_sale=1的记录。')
pg('（6）t_cart（购物车表）：id（主键）、user_id、product_id、quantity（DEFAULT 1）、create_time、update_time（ON UPDATE CURRENT_TIMESTAMP自动更新）、INDEX idx_user_id索引。')
pg('（7）t_order（订单表）：id（主键）、order_no（VARCHAR(50) UNIQUE订单编号，格式ORD+yyyyMMddHHmmss+6位随机码）、user_id、total_price（DOUBLE）、status（VARCHAR(20) DEFAULT待付款）、create_time、INDEX idx_order_no和idx_user_id索引。')
pg('MyBatis持久层使用5个XML映射文件管理SQL语句。DessertMapper.xml中使用<resultMap>精确定义product表9个字段到Product实体属性的映射。selectPage（前台）在WHERE子句硬编码p.is_on_sale=1条件确保只返回上架商品；selectPageAdmin（管理后台）不加此限制。动态SQL使用<where>和<if test>标签组合——当参数非空时拼接模糊搜索、分类筛选和价格区间条件。所有LEFT JOIN连表查询通过LEFT JOIN category c ON p.cat_id=c.id关联获取分类名称。')

hd('4.2 核心模块开发', 2)
pg('【用户认证与授权模块】CustomUserDetailsService（位于security包）实现UserDetailsService接口，重写loadUserByUsername方法：通过UserMapper.findByUsername()从t_user表LEFT JOIN t_user_role和t_role表获取用户信息和角色列表，将role字段封装为SimpleGrantedAuthority集合，构造Spring Security的UserDetails对象返回。WebSecurityConfig（位于config包）继承WebSecurityConfigurerAdapter，配置了文件级访问控制链：/css/**、/img/**、/register、/h2-console/**允许permitAll()匿名访问；/admin/**和/category/**仅hasAuthority(ROLE_admin)管理员可访问；/cart/**所有authenticated()登录用户可访问；/dessert/add、/dessert/edit/**、/dessert/delete/**、/dessert/toggle/**仅管理员可访问；其余路径需登录。自定义登录页/loginPage("/login")，登录成功跳转/index，失败跳转/login?error=true。')
pg('【商品管理模块】DessertController（映射/dessert路径）是商品功能的中心控制器。list()方法接收6个查询参数调用DessertService.getPage()获取PageHelper物理分页数据。detail()方法根据@PathVariable Long id查询商品详情（通过@Cacheable缓存）。add()和edit()方法接收MultipartFile photoFile参数，通过resolvePhotoUrl()处理图片优先级逻辑——文件上传（UUID命名→Files.createDirectories创建目录→file.transferTo写入磁盘）→手动URL→保留原图。toggle()方法实现上下架切换——读取isOnSale状态取反后调用toggleSale()更新数据库并清除缓存。DessertService中getPage()（前台）仅返回上架商品，getPageAdmin()（管理后台）返回全部商品。')
pg('【购物车与订单模块】CartService提供6个核心方法：getUserCart(userId)查列表（连表获取商品名/价格/图片URL）；addToCart(userId,productId,quantity)智能去重——先查重，已存在则累加数量，不存在则新增；getCartCount(userId)使用Stream流式计算总数量；updateQuantity/removeItem修改单项；clearCart清空。全部写操作标记@Transactional。')
pg('CartController提供7个端点：list（GET展示列表）、add（POST表单提交跳转）、addAjax（POST+@ResponseBody返回JSON——含success/message/cartCount字段，用于详情页Ajax交互）、update（POST修改数量）、remove（GET /remove/{id}）、clear（GET /clear清空）、checkout（POST提交订单）。getCurrentUserId()方法从SecurityContextHolder获取Authentication→提取username→UserService.findByUsername()查完整User对象→返回userId。')
pg('OrderService.createOrder(userId)实现购物车→订单转换流程：查购物车→判空→遍历累加subtotal得出总金额→DateTimeFormatter生成ORD+yyyyMMddHHmmss+UUID前6位大写随机码→设置状态为待付款→插入t_order→清空购物车。整体在@Transactional事务保护下执行。')
pg('【管理后台模块】AdminController（映射/admin路径，限制仅ROLE_admin可访问）提供3个端点。dashboard()聚合看板数据：DessertService.countAll()总商品数、UserMapper.countAll()总用户数、OrderMapper.selectAll()全部订单列表。近7天订单趋势使用LinkedHashMap按日期归并统计，生成trendDays（MM-DD标签）和trendValues（订单数量）两个List。orderList()获取全部订单列表，每条显示订单号/用户名/金额/状态标签/操作下拉框。updateStatus()接收订单ID和目标状态调用orderMapper.updateStatus()更新。')

hd('4.3 缓存优化（声明式+分布式双层缓存架构）', 2)
pg('系统针对不同数据访问特征采用分层缓存策略。Spring Boot启动类DessertApplication通过@EnableCaching开启声明式缓存，同时exclude={RedisAutoConfiguration.class, RedisRepositoriesAutoConfiguration.class}排除Redis自动配置以避免Redis未安装时启动报错。')
pg('第一层——声明式缓存（Spring Cache抽象层）。DessertService.getById(id)标注@Cacheable(value="product", key="#id")——首次查询执行SQL后结果自动存入缓存，后续相同ID查询直接从缓存返回，完全跳过数据库访问。update(product)标注@CachePut(value="product", key="#product.id")——更新后将新数据写入缓存保证同步。delete(id)和toggleSale(id,onSale)标注@CacheEvict(value="product", key="#id")——数据变更或删除后立即清除对应缓存条目避免脏读。')
pg('第二层——分布式缓存（RedisTemplate编程式控制）。CategoryService.getAll()方法实现了完整缓存优先逻辑：①通过isRedisAvailable()尝试ping Redis判断可用性；②可用时调用redisTemplate.opsForValue().get("category:all")尝试读取——命中则直接返回（日志"Redis缓存命中"），未命中则查MySQL并写入Redis（key="category:all"，TTL=30分钟）；③不可用时自动降级为ConcurrentHashMap内存缓存方案——内部CacheEntry类封装数据和过期时间戳，通过isExpired()判断是否过期。增删改操作均调用clearCache()同步清除Redis键值和内存缓存条目（日志"数据已变更，缓存已清除"）。此设计保证了Redis安装与否系统均可正常运行，实现了优雅降级。')
doc.add_page_break()

# ====================================================================
# 第5章
# ====================================================================
hd('第5章 系统测试')
hd('5.1 功能测试', 2)
pg('系统功能测试覆盖了全部7个功能模块的完整业务场景：')
pg('（1）用户认证——admin/123456登录成功跳转/index，Header显示用户名和管理员标识；bob/123456登录验证普通用户正常；错误密码验证提示"用户名或密码错误"；退出验证显示"已安全退出"。新用户注册后使用新账号登录验证注册功能正常。')
pg('（2）角色权限——bob登录后侧边栏仅显示3个普通菜单，不显示管理菜单；操作列仅显示详情按钮；访问/category/list被拦截跳转403页。admin登录后验证全部6个菜单可见且功能正常。')
pg('（3）商品CRUD+上下架——admin添加测试商品（上传本地JPG图片），验证列表页缩略图正常、详情页大图正确；编辑价格验证修改成功；点击下架验证bob不可见此商品；点击上架验证恢复可见。')
pg('（4）多条件搜索+分页——搜索关键词验证模糊匹配；选择分类验证筛选正确；价格区间验证范围过滤；三条件组合验证逻辑与；验证首页/上一页/下一页/尾页翻页功能及URL参数保留。')
pg('（5）Ajax交互——商品详情页调整数量为3，点击加入购物车，验证按钮状态变化（添加中→已添加）和提示信息显示购物车件数。')
pg('（6）购物车+订单——验证购物车商品缩略图/名称/单价/数量/小计正确；点击±按钮验证数量和小计联动更新；验证不能减至0以下；移除验证消失；多商品合计验证自动计算；点击结算验证生成订单号显示总金额，购物车被清空。')
pg('（7）管理后台——验证统计卡片数据正确；ECharts柱状图正常渲染蜜桃粉到薰衣草紫渐变柱体；订单列表包含刚创建的订单；切换状态下拉为已发货后点击更新验证修改成功。')

hd('5.2 界面测试', 2)
pg('界面测试在Google Chrome 126、Microsoft Edge 126和Mozilla Firefox 128三种主流浏览器上进行。所有页面的毛玻璃效果在现代浏览器中完美渲染，CSS Grid和Flexbox布局在不同分辨率下表现一致。配色在各浏览器中颜色还原准确，渐变过渡自然。')
pg('响应式测试中，768px以下侧边栏收窄至180px、搜索栏换行为垂直排列、卡片由三列变为单列；480px以下侧边栏隐藏，适配手机端浏览。登录页浮动emoji泡泡动画在Chrome和Edge中流畅运行。按钮弹性缩放动画交互自然。商品详情页图片上传预览和Ajax加入购物车在所有浏览器中功能正常。整体界面配色柔和统一，文字层级清晰，交互反馈即时。')
doc.add_page_break()

# ====================================================================
# 第6章
# ====================================================================
hd('第6章 小结')
pg('在本次课程设计中主要完成了以下几个方面的工作：')
pg('1）系统学习了Spring Boot 2.7、MyBatis、Spring Security、Thymeleaf、Redis、ECharts等主流JavaEE技术栈的官方文档和最佳实践，深入理解了Spring Boot自动配置原理、MyBatis动态SQL构建机制、Spring Security过滤器链认证流程、Redis缓存策略与数据一致性保障方案等核心技术原理。')
pg('2）完成了智慧商品信息管理系统的全部开发工作，严格遵循软件工程标准流程。系统最终实现了7张数据库表、6个实体类、5个Mapper接口及XML映射文件、5个Service服务层、6个Controller控制器（Home/Dessert/Cart/Category/User/Admin）、12个Thymeleaf模板页面、1345行CSS设计令牌体系的功能规模。')
pg('3）在技术实现上体现了多项工程化设计思维：(a)MVC三层分层架构实现关注点分离；(b)RBAC基于角色的访问控制模型实现权限隔离；(c)声明式缓存+Redis分布式缓存双层架构配合内存降级方案；(d)PageHelper物理分页避免全表扫描；(e)MultipartFile+UUID文件上传处理；(f)Fetch API+@ResponseBody实现前后端Ajax异步交互；(g)Thymeleaf sec:authorize标签实现前端动态权限菜单；(h)CSS Design Token体系（:root变量+语义化命名）实现全局样式统一管理。')
pg('4）在UI设计上独创了奶油可爱高级风设计语言——通过奶油白/蜜桃粉/薰衣草紫/香槟金四色体系和Glassmorphism毛玻璃全局应用，营造出温暖柔和、具有差异化特色的视觉体验，在众多采用默认Bootstrap或深蓝商务风格的课程设计作品中形成了鲜明的辨识度。')
pg('5）完成了课程设计报告的撰写，对各阶段的设计思路、技术选型理由、数据库E-R模型、核心代码逻辑和实现细节做了系统性的阐述和总结。')
pg('本次设计虽然全面完成了课程要求并在UI美观度、业务完整性和系统扩展性方面做了大量超出要求的额外工作，但仍有可以进一步完善的方向。首先，当前前端基于Thymeleaf服务端渲染+iframe伪单页框架，未来可考虑采用Vue 3+Element Plus前后端分离架构提升组件复用性。其次，商品搜索目前使用MySQL LIKE模糊查询，数据量增大后可引入Elasticsearch全文检索。再次，购物车当前存储在数据库表中，高并发场景下可迁移至Redis缓存减少数据库写压力。此外，未来还可扩展订单物流追踪、数据导出（Excel/CSV）、操作日志审计（Spring AOP）、图形验证码登录保护等功能。')
pg('通过本次课程设计，我深刻体会到了一个完整Web应用从零到一的设计实现全过程。在攻克Spring Security配置不生效、MyBatis字段映射错误、Redis连接超时降级、ECharts CDN被墙导致看板白屏（后改用国内BootCDN异步加载解决）、CSS绝对定位在表格单元格失效导致缩略图不显示（后改用简单img+固定尺寸解决）等一系列技术难题的过程中，我锻炼了独立分析和解决复杂工程问题的能力。本次课程设计不仅巩固了课堂理论知识，更积累了宝贵的全栈项目实战经验，为未来的学习和职业发展奠定了坚实基础。')

# 保存
out = r'D:\deepseek\deepseek\dessert-management\课程设计报告-智慧商品信息管理系统-马椿慧.docx'
doc.save(out)
print('OK: ' + out)
