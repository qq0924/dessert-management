# -*- coding: utf-8 -*-
"""生成课程设计报告 Word 文档 —— 精准匹配最终版系统"""
import os, sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

doc = Document()
section = doc.sections[0]
section.page_width = Cm(21)
section.page_height = Cm(29.7)

style = doc.styles['Normal']
style.font.name = 'SimSun'
style.font.size = Pt(12)
style.element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')

def H(text, level=1):
    hd = doc.add_heading(text, level=level)
    for r in hd.runs:
        r.font.name = 'SimHei'
        r._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimHei')

def P(text, bold=False, align=None, sz=12, fn='SimSun'):
    pg = doc.add_paragraph()
    if align: pg.alignment = align
    pg.paragraph_format.space_after = Pt(6)
    pg.paragraph_format.line_spacing = 1.5
    run = pg.add_run(text)
    run.font.name = fn; run.font.size = Pt(sz); run.bold = bold
    run._element.rPr.rFonts.set(qn('w:eastAsia'), fn)

# ===== 封面 =====
for _ in range(4): doc.add_paragraph()
P('桂林航天工业学院', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sz=22, fn='SimHei')
P('课程设计存档材料', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sz=18, fn='SimHei')
doc.add_paragraph()
for lb, vl in [
    ('课程名称：', 'JavaEE编程课程设计'),
    ('开课学期：', '2025—2026学年第二学期'),
    ('专    业：', '数据科学与大数据技术'),
    ('班    级：', '2024数据科学与大数据技术3班'),
    ('姓    名：', '马椿慧'),
    ('学    号：', '2024100300342'),
    ('指导老师：', '唐海涛'),
    ('报告日期：', '2026年07月04日'),
]: P(lb + vl, align=WD_ALIGN_PARAGRAPH.CENTER, sz=14)
doc.add_page_break()

# ===== 任务书 =====
H('桂林航天工业学院课程设计任务书')
for lb, vl in [
    ('设计题目：', '智慧商品信息管理系统'),
    ('学生姓名：', '马椿慧'),
    ('课程名称：', 'JavaEE编程课程设计'),
    ('专业班级：', '2024数据科学与大数据技术3班'),
    ('地    点：', '巡天楼612'),
    ('起止时间：', '2026.06.30-2026.07.04'),
]: P(lb + vl)
P('一、实训项目名称：智慧商品信息管理系统', bold=True)
P('二、实训目的与要求：本项目旨在通过一个完整的企业级Web应用开发，串联JavaEE课程所学的全部核心技术点。要求独立完成项目环境搭建、数据库交互、前端页面动态渲染、系统安全访问控制、购物车与订单业务、管理后台数据可视化以及高并发缓存优化。最终交付一个功能完善、界面美观、安全可靠、性能优良的综合信息化系统。')
P('三、数据库环境准备：在本地MySQL或学院公用数据库（主机129.204.142.57，用户名root，密码Bigdata22！）中创建smart_shop_mch数据库并执行init.sql脚本。系统包含t_user、t_role、t_user_role、category、product（含is_on_sale字段）、t_cart、t_order共7张核心数据表，覆盖用户-角色-权限模型、商品分类与详情、购物车与订单完整业务链。')
P('四、阶段性实训任务：阶段一搭建伪单页框架与多环境配置；阶段二打通持久层与数据基础渲染（MyBatis + Thymeleaf）；阶段三动态条件搜索与PageHelper物理分页；阶段四Spring Security认证授权与RBAC动态菜单；阶段五@Cacheable声明式缓存+RedisTemplate分布式缓存双重优化。扩展任务包括：购物车模块（去重/加减/清空/结算）、订单模块（生成/状态管理）、管理控制台看板（ECharts柱状图）、商品详情页（Ajax异步交互）、图片文件上传（MultipartFile+UUID）、商品上下架切换、前端奶油可爱高级风UI重构（Glassmorphism毛玻璃全局应用）。')
P('五、设计进度：06.30前端AI开发入门 → 07.01数据库设计及后端功能开发 → 07.02购物车与订单模块开发+UI重构为奶油可爱高级风 → 07.03管理后台看板与订单管理+商品详情页+图片上传功能 → 07.04全面测试并上传GitHub。')
P('指导教师：唐海涛    教研室主任：袁媛')
P('2026年06月30日')
doc.add_page_break()

# ===== 报告封面 =====
for _ in range(3): doc.add_paragraph()
P('本科课程设计报告', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sz=22, fn='SimHei')
doc.add_paragraph()
for lb, vl in [
    ('课程名称：', 'JavaEE编程课程设计'),
    ('开课学期：', '2025—2026学年第二学期'),
    ('学    院：', '理学院'),
    ('题    目：', '智慧商品信息管理系统'),
    ('专业班级：', '2024数据科学与大数据技术3班'),
    ('学    号：', '2024100300342'),
    ('学生姓名：', '马椿慧'),
    ('指导教师：', '唐海涛'),
    ('报告日期：', '2026年07月04日'),
]: P(lb + vl, align=WD_ALIGN_PARAGRAPH.CENTER, sz=14)
P('成绩：                （五级）', align=WD_ALIGN_PARAGRAPH.CENTER, sz=14)
doc.add_page_break()

# ===== 评分标准 =====
H('课程设计评分标准')
P('平时（20%）：全勤、学习态度端正、实验认真、积极回答问题——优秀(90-100)；偶有缺勤、回答问题较积极——良好(80-89)；旷课2次以内、实验认真——中(70-79)；旷课2次以上——及格(60-69)；经常旷课——不及格(<60)。')
P('算法设计（40%）：系统架构涵盖MVC三层分层、RBAC权限模型、双层缓存策略（声明式+Redis分布式）、购物车去重算法、订单生成流程、文件上传处理等多项核心算法思维。')
P('课程设计报告（40%）：报告有理有据、演示操作熟练、内容与实际代码严格对应；论文结构合理、格式规范——优秀(90-100)。')
P('总评：_________')
doc.add_page_break()

# ===== 目录 =====
H('目  录')
for item in [
    '第1章 引言：背景介绍',
    '第2章 课程设计准备',
    '  2.1 课程设计目的',
    '  2.2 课程设计预备知识',
    '  2.3 课程设计软硬件要求',
    '  2.4 课程设计流程',
    '第3章 网站前端设计',
    '  3.1 奶油可爱高级风UI设计体系',
    '  3.2 前端技术实现（Thymeleaf+CSS+JavaScript）',
    '第4章 数据库及后端开发',
    '  4.1 数据库设计（7张表完整E-R模型）',
    '  4.2 核心模块开发（认证授权/商品管理/购物车/订单/管理后台）',
    '  4.3 缓存优化（声明式缓存+Redis分布式缓存双重架构）',
    '第5章 系统测试',
    '  5.1 功能测试',
    '  5.2 界面测试',
    '第6章 小结',
]: P(item)
doc.add_page_break()

# ====================================================================
# 第1章
# ====================================================================
H('第1章 引言：背景介绍')
P('在互联网技术高速发展的今天，企业信息化建设已成为提升运营效率和市场竞争力的关键手段。商品信息管理系统作为企业的核心基础设施，承担着商品分类管理、库存监控、价格调整和信息检索等重要职责。一个设计良好的商品管理系统不仅能够规范业务流程，还能通过数据分析和智能决策为企业创造更大的商业价值。')
P('本课程设计以"智慧商品信息管理系统"为题目，基于Spring Boot 2.7.18框架，整合MyBatis持久层、Thymeleaf模板引擎、Spring Security安全框架、Redis缓存中间件以及ECharts数据可视化图表库，构建了一个功能完备、安全可靠、性能优良、界面美观的企业级Web应用。系统采用Java 17作为开发语言，Maven进行项目管理，MySQL 8.0作为生产数据库（开发环境使用H2内存数据库以实现零配置快速启动）。')
P('本系统具有以下几大特色。第一，实现了基于角色的访问控制（RBAC）：管理员拥有商品增删改查、分类管理、订单管理和管理控制台访问等全部权限，普通用户只能浏览商品、使用购物车和下单。第二，设计了完整的电商业务闭环——从商品浏览、多条件搜索、详情查看，到加入购物车、订单生成、状态追踪，覆盖了商品流通的完整链路。第三，引入了is_on_sale上下架机制：管理员可随时切换商品的上架与下架状态，下架商品对普通用户完全不可见，实现了灵活的商品展示管理。第四，构建了双层缓存架构：声明式缓存（@Cacheable/@CachePut/@CacheEvict注解）针对高频单体查询，Redis分布式缓存针对全部分类列表，同时具备Redis不可用时的ConcurrentHashMap内存缓存自动降级能力。第五，管理后台集成了ECharts数据可视化看板，直观展示总商品数、总订单数、总用户数三大核心指标以及近7天订单量趋势柱状图。第六，前端采用独创的"奶油可爱高级风"设计语言——以奶油白（#FFFDF5）为主色调，蜜桃粉（#FFB6C1）、薰衣草紫（#C3B1E1）和香槟金（#F7E7CE）作为点缀，全局应用Glassmorphism毛玻璃效果（backdrop-filter: blur()），营造出温馨、柔和、高级的视觉体验，在众多课程设计作品中形成了鲜明的差异化特色。')
doc.add_page_break()

# ====================================================================
# 第2章
# ====================================================================
H('第2章 课程设计准备')
H('2.1 课程设计目的', 2)
for item in [
    '（1）深入理解Spring Boot框架的自动配置原理和起步依赖机制，掌握多环境配置（application-dev.yml/H2和application-prd.yml/MySQL）的实战应用；',
    '（2）掌握Thymeleaf模板引擎与Spring Security安全标签库的集成使用，包括th:each循环、th:if条件、th:text文本、th:src图片、th:classappend动态样式以及sec:authorize权限控制等核心属性；',
    '（3）掌握MyBatis的XML映射方式编写多表LEFT JOIN联查和动态SQL（<where>、<if test="...">标签），理解resultMap结果映射与map-underscore-to-camel-case自动驼峰转换的原理；',
    '（4）掌握Spring Security从数据库加载用户与角色信息（自定义UserDetailsService）并配置URL级权限拦截（antMatchers链式授权）的完整实现；',
    '（5）掌握Redis在Web应用中的实际应用——声明式Spring Cache注解和编程式RedisTemplate两种缓存模式的适用场景和实现差异，以及Redis不可用时的优雅降级方案；',
    '（6）掌握PageHelper物理分页插件的使用和前端分页控件的联动设计；',
    '（7）掌握MultipartFile文件上传的处理流程，以及Fetch API实现Ajax异步交互（@ResponseBody返回JSON）的前后端协作方式；',
    '（8）掌握ECharts图表库的数据注入（Thymeleaf JavaScript Inline）和动态异步加载技术；',
    '（9）培养独立完成企业级Web应用全栈开发的能力和工程化思维。',
]: P(item)

H('2.2 课程设计预备知识', 2)
P('（1）Java编程语言：面向对象（封装、继承、多态）、集合框架（List/Map/Set）、Lambda表达式与Stream流式操作、注解的定义与使用。')
P('（2）数据库基础：MySQL的CREATE TABLE/INSERT/SELECT/UPDATE/DELETE语句、LEFT JOIN多表联查、INDEX索引创建、聚合函数（COUNT/SUM）等。')
P('（3）Web开发基础：HTTP协议（GET/POST方法、302重定向、403禁止访问）、HTML标签与属性、CSS布局（Flexbox弹性布局、Grid网格布局、@media响应式查询）、JavaScript DOM操作与Fetch API异步请求。')
P('（4）Maven项目管理：pom.xml依赖配置、插件管理、多环境Profile切换。')
P('（5）Git版本控制：git init/add/commit/log/push等基本操作流程。')

H('2.3 课程设计软硬件要求', 2)
P('硬件要求：PC机（Intel Core i5及以上处理器、8GB及以上内存、256GB及以上固态硬盘）。')
P('软件要求：Windows 10/11 64位系统；JDK 17；IntelliJ IDEA 2023.1+；MySQL 8.0+；Redis 6.0+（可选，不可用时自动降级）；Maven 3.8+；Git；Navicat或DBeaver。')

H('2.4 课程设计流程', 2)
P('本次课程设计严格遵循软件工程标准开发流程，按照"需求分析→环境搭建→数据库设计→后端开发→前端开发→安全集成→缓存优化→功能扩展→UI美化→系统测试"的顺序推进。首先明确系统需实现的全部功能模块和技术选型；然后使用Maven搭建Spring Boot项目骨架，配置application-dev.yml（H2内存数据库）和application-prd.yml（学院MySQL服务器）两个环境Profile；之后设计7张数据库表的ER模型并编写init.sql和data.sql初始化脚本；接着按照Controller→Service→Mapper三层架构依次完成各功能模块的编码；同时编写12个Thymeleaf模板页面；集成Spring Security实现认证授权后，加入Redis双层缓存优化；在核心功能稳定后，扩展开发购物车与订单模块、管理后台看板与订单管理、商品详情页和图片上传功能；最后对前端CSS进行整体重构——从深蓝商务风升级为奶油可爱高级风，全局应用Glassmorphism毛玻璃效果；完成后进行7大类功能测试和3种浏览器的界面兼容性测试，确认系统运行正常后交付。')
doc.add_page_break()

# ====================================================================
# 第3章
# ====================================================================
H('第3章 网站前端设计')
H('3.1 奶油可爱高级风UI设计体系', 2)
P('本系统CSS文件（style.css，共1345行）定义了一套完整的设计令牌（Design Token）体系，通过CSS自定义属性（:root变量）管理全局样式。配色方面，定义了四大主色调——奶油白（--cream: #FFFDF5）、蜜桃粉（--peach: #FFB6C1）、薰衣草紫（--lavender: #C3B1E1）和香槟金（--champagne: #F7E7CE），以及深色变体（--peach-dark: #FF9AAE、--lavender-dark: #A991D4）和浅色变体（--peach-light: #FFD1D9、--lavender-light: #E0D4F0）。文字色采用暖灰紫色系（--text-primary: #4A3F4F / --text-secondary: #8B7E90），避免纯黑带来的生硬感。')
P('质感方面，全局运用了Glassmorphism毛玻璃效果，核心实现方式为三层叠加：半透明背景（--glass-bg: rgba(255,253,245,0.65)）、背景模糊（backdrop-filter: blur(20px) saturate(180%)）和细腻的蜜桃粉色边框（--glass-border: rgba(255,182,193,0.35)），辅以薰衣草紫色系阴影（--shadow-float、--shadow-card、--shadow-modal三个层级）。所有卡片、导航栏、侧边栏、表单容器、弹窗、按钮均应用了此效果。页面body背景采用四色柔和渐变（linear-gradient(135deg, cream→cream-dark→#FFF0F3→#F8F0FF)），并通过::before伪元素叠加三个装饰性径向渐变圆点（蜜桃粉、薰衣草紫、香槟金），增强了页面的层次感和趣味性。')
P('交互设计方面，按钮使用了cubic-bezier(0.34,1.56,0.64,1)弹性缩放曲线，悬停时scale(1.06)放大并伴随阴影增强；卡片悬停时translateY(-8px)向上浮动；菜单项悬停有translateX(4px)右滑动画；Header LOGO图标有softBounce无限上下弹跳动画。登录页面通过::before伪元素放置了浮动emoji泡泡装饰（🧁🍰🍓🍩✨🎀🌸💖🍪🧸）的25秒循环动画。字体使用系统圆体优先方案（--font-title: PingFang SC / HarmonyOS Sans SC / Microsoft YaHei UI）。')
P('管理后台部分在保持整体风格一致的基础上，采用更深的文字色（#4A3F4F）和浅色背景确保数据清晰可读。统计卡片（.stats-grid）采用Grid网格布局配合毛玻璃质感，图表容器（.chart-card）同样使用毛玻璃背景。ECharts柱状图使用蜜桃粉到薰衣草紫的LinearGradient渐变填充，X/Y轴配色与整体设计令牌保持一致。')

H('3.2 前端技术实现（Thymeleaf+CSS+JavaScript）', 2)
P("系统包含12个Thymeleaf模板页面，全部位于templates目录下。主框架页Index.html采用iframe伪单页架构，外层由三部分组成：顶部Header导航栏（sticky定位，62px高度，毛玻璃背景）、左侧Sidebar功能菜单栏（220px宽度，毛玻璃背景）、右侧Content内容区（flex:1填充剩余空间，通过iframe加载子页面）。侧边栏使用sec:authorize控制管理员专属入口显隐：普通用户仅见首页/商品管理/我的购物车三个入口，管理员额外可见分类管理/管理控制台/订单管理三个入口。")
P('商品列表页（dessert/list.html）实现了完整的数据展示与交互。顶部搜索栏包含keyword文本输入、categoryId分类下拉选择、minPrice/maxPrice价格区间输入，使用GET表单提交保留查询参数到URL。商品数据通过th:each="p : ${products}"循环渲染为表格行，每行包含商品缩略图（52×52px，class="list-thumb"，使用object-fit:cover裁剪，onerror事件自动降级显示🍰占位符）、ID、名称、分类标签（status-badge样式）、价格（蜜桃粉色span.price）、发布日期和操作按钮列。操作列对所有用户显示"🔍详情"按钮（跳转/dessert/detail/{id}）；管理员额外显示"✏️编辑""📴下架/✨上架"（th:classappend根据p.onSale动态切换btn-warning/btn-success样式）和"🗑️"删除按钮。分页控件包含首页/上一页/数字页码/尾页按钮，URL中保留所有搜索条件。')
P('商品详情页（dessert/detail.html）采用左右分栏Flexbox卡片布局。左侧为大图展示区（class="detail-image"），若product.photoUrl非空则渲染<img>标签（class="detail-img-real"，绝对定位+object-fit:cover填充），onerror失败时自动切换为🍰占位；若photoUrl为空则直接显示🍰占位。右侧信息区（class="detail-info"）依次展示：商品名称（26px加粗圆体标题）、分类标签+上架状态、大号价格数字（¥符号24px+数字36px蜜桃粉色）、商品描述和发布日期。底部为交互操作区：数量±选择器（quantity-btn样式按钮）+ "🛒加入购物车"按钮。点击按钮后通过JavaScript Fetch API发送POST请求到/cart/addAjax（参数productId和quantity），后端@ResponseBody返回JSON（success/message/cartCount字段），前端根据success显示✅已添加或❌请先登录提示，按钮状态同步更新。')
P('购物车页面（cart/list.html）展示当前登录用户的所有购物车商品。每行包含56×56px商品缩略图（class="cart-img-placeholder"）、名称、单价、数量±按钮（通过POST提交到/cart/update）、小计（自动计算productPrice×quantity）、删除按钮（GET /cart/remove/{id}）。底部为cart-summary结算栏：显示商品种类数和合计总金额（Thymeleaf #aggregates.sum聚合）。提供"🗑️清空购物车"（/cart/clear）和"✨立即结算"（POST /cart/checkout）两个操作按钮。结算时OrderService.createOrder()遍历购物车项累加subtotal得出总金额，生成ORD+时间戳+UUID前6位的唯一订单号，在@Transactional事务中插入订单并清空购物车。空购物车状态显示🛒图标和"去逛逛"引导按钮。')
P('商品添加/编辑页（dessert/add.html）复用于两种场景，通过product是否为null动态切换form的action和按钮文字。表单enctype设multipart/form-data支持文件上传。图片区域提供两种输入方式：点击虚线框或拖拽图片到上传区域（accept="image/*"，支持JPG/PNG/GIF/WebP），选中后FileReader即时预览；底部提供"或输入URL"备用文本框。后端DessertController的resolvePhotoUrl()方法处理优先级逻辑——文件上传优先（MultipartFile→UUID生成唯一文件名→保存到static/img/→返回/img/xxx.jpg路径），否则使用手动输入的URL，两者皆空时（编辑场景）保留原有图片URL不变。')
P('管理控制台看板（admin/dashboard.html）顶部使用.stats-grid三列Grid布局展示统计卡片——总商品数（🍰图标）、总订单数（📦图标）、总用户数（👤图标），数据通过${totalProducts}/${totalOrders}/${totalUsers}注入。下方图表区域渲染近7天订单量趋势柱状图。ECharts库通过动态创建script元素从国内BootCDN异步加载，使用Thymeleaf JavaScript Inline语法（/*[[${trendDays}]]*/和/*[[${trendValues}]]*/）将后端Java List数据注入图表配置。柱体采用蜜桃粉到薰衣草紫的vertical LinearGradient渐变色，顶部圆角8px。订单管理页（admin/order/list.html）以表格展示全部订单，每条订单右侧提供下拉选择框（待付款/已发货/已完成）和"💾更新"按钮，POST提交到/admin/order/status修改状态。')
P('登录页（Login.html）采用居中毛玻璃卡片布局（auth-page→auth-card），背景叠加浮动emoji泡泡动画，表单包含用户名和密码输入框及渐变色登录按钮。注册页（Register.html）增加了确认密码字段。403禁止访问页（error/403.html）使用温柔的粉色系设计，替换传统刺眼的红色警告。')
doc.add_page_break()

# ====================================================================
# 第4章
# ====================================================================
H('第4章 数据库及后端开发')
H('4.1 数据库设计（7张表完整E-R模型）', 2)
P('系统数据库名为smart_shop_mch，使用MySQL 8.0数据库。字符集统一采用utf8mb4以支持emoji等特殊字符。通过application-dev.yml配置H2内存数据库实现开发环境零配置启动，application-prd.yml配置学院服务器MySQL用于生产环境，Spring Boot通过spring.profiles.active=dev/prd实现环境自动切换。系统共设计7张核心数据表，涵盖用户-角色-权限、商品分类与详情、购物车与订单的完整业务数据模型：')
P('（1）t_user（用户表）——存储系统用户的登录凭据和状态信息。字段：id（INT AUTO_INCREMENT PRIMARY KEY自增主键）、username（VARCHAR(200) NOT NULL登录账号）、password（VARCHAR(200) NOT NULL密码，使用{noop}前缀标识明文存储便于开发测试）、active（INT(1) DEFAULT 1账户启用标志）。预置admin和bob两个用户，密码均为123456。')
P('（2）t_role（角色表）——存储系统角色定义。字段：id（自增主键）、role（VARCHAR(200)角色名称）。预置ROLE_admin（管理员）和ROLE_normal（普通用户）两个角色。')
P('（3）t_user_role（用户角色关联表）——实现用户与角色之间的多对多关联。字段：id（自增主键）、user_id（INT关联t_user.id）、role_id（INT关联t_role.id）。admin→ROLE_admin，bob→ROLE_normal。')
P('（4）category（商品分类表）——存储商品分类信息。字段：id（自增主键）、name（VARCHAR(100) NOT NULL分类名称）、descp（VARCHAR(500)分类描述）。预置"数码电子""图书教材""生活居家"三个分类。')
P('（5）product（商品详情表）——系统的中心数据表。字段：id（自增主键）、name（VARCHAR(100) NOT NULL商品名称）、photo_url（VARCHAR(500)图片URL路径）、price（DOUBLE价格）、descp（VARCHAR(500)详细描述）、release_date（DATE发布日期）、cat_id（INT外键关联category.id）、is_on_sale（TINYINT(1) DEFAULT 1上下架标志——1上架0下架）。预置5个示例商品（高性能轻薄本5999元、Spring Boot实战69元、MyBatis底层原理59元、纯棉亲肤毛巾29.9元、无线降噪耳机499元），默认全部上架。is_on_sale字段使得管理员可以通过"下架"按钮隐藏特定商品而不删除数据，前台用户的商品列表查询仅返回is_on_sale=1的记录。')
P('（6）t_cart（购物车表）——存储用户的临时购物车数据。字段：id（自增主键）、user_id（INT NOT NULL关联t_user.id）、product_id（INT NOT NULL关联product.id）、quantity（INT NOT NULL DEFAULT 1商品数量）、create_time（DATETIME创建时间）、update_time（DATETIME更新时间，ON UPDATE CURRENT_TIMESTAMP自动更新）、INDEX idx_user_id（user_id索引加速按用户查询）。')
P('（7）t_order（订单表）——存储用户提交的订单数据。字段：id（自增主键）、order_no（VARCHAR(50) NOT NULL UNIQUE订单编号，格式ORD+yyyyMMddHHmmss+6位随机码）、user_id（INT NOT NULL关联t_user.id）、total_price（DOUBLE NOT NULL订单总金额）、status（VARCHAR(20) NOT NULL DEFAULT \"待付款\"订单状态）、create_time（DATETIME创建时间）、INDEX idx_order_no和INDEX idx_user_id索引。')
P('MyBatis持久层使用XML映射文件（DessertMapper.xml、CategoryMapper.xml、UserMapper.xml、CartMapper.xml、OrderMapper.xml共5个映射文件）管理SQL语句。DessertMapper.xml中使用<resultMap>精确定义了product表的9个字段到Product实体属性的映射（包括category_name和is_on_sale两个联查/扩展字段）。selectPage（前台用户）在WHERE子句中硬编码p.is_on_sale=1条件确保只返回上架商品；selectPageAdmin（管理后台）不加此限制返回全部商品。动态SQL使用<where>和<if test="...">标签组合——当keyword非空时拼接AND p.name LIKE CONCAT('%',#{keyword},'%')模糊搜索条件；当categoryId非空时拼接AND p.cat_id=#{categoryId}分类筛选条件；当minPrice/maxPrice非空时拼接价格区间条件。count()和countAdmin()方法使用相同条件统计总记录数。所有LEFT JOIN连表查询通过LEFT JOIN category c ON p.cat_id=c.id关联获取分类名称。')

H('4.2 核心模块开发', 2)
P('【用户认证与授权模块】CustomUserDetailsService（位于security包）实现UserDetailsService接口，重写loadUserByUsername方法：通过UserMapper.findByUsername()从t_user表LEFT JOIN t_user_role和t_role表获取用户基本信息及关联的角色列表，将role字段（如"ROLE_admin"）封装为SimpleGrantedAuthority集合，构造Spring Security的UserDetails对象返回。WebSecurityConfig（位于config包）继承WebSecurityConfigurerAdapter，在configure(HttpSecurity)中配置了文件级访问控制链：/css/**、/img/**、/js/**等静态资源和/register、/h2-console/**允许permitAll()匿名访问；/admin/**和/category/**仅hasAuthority("ROLE_admin")管理员可访问；/cart/**所有authenticated()登录用户可访问；/dessert/add、/dessert/edit/**、/dessert/delete/**、/dessert/toggle/**等敏感操作仅管理员可访问；其余路径需登录。自定义登录页/loginPage("/login")，登录成功跳转/index，失败跳转/login?error=true，退出跳转/login?logout=true。关闭CSRF防护允许Thymeleaf表单正常提交，允许H2控制台的同源iframe嵌套。')
P('【商品管理模块】DessertController（映射/dessert路径）是商品功能的中心控制器。list()方法接收6个查询参数调用DessertService.getPage()获取PageHelper物理分页数据，将products列表、total总记录数、page当前页、totalPages总页数、categories分类列表注入Model。detail()方法根据@PathVariable Long id查询商品详情（通过@Cacheable缓存），支持RESTful路径/dessert/detail/{id}。add()和edit()方法接收MultipartFile photoFile参数，通过resolvePhotoUrl()私有方法处理图片：优先保存上传文件（使用UUID生成唯一名，Files.createDirectories创建img目录，file.transferTo写入磁盘），其次使用手动输入的photoUrl，均无则保留原图。toggle()方法实现上下架切换——读取当前isOnSale状态取反后调用DessertService.toggleSale()更新数据库并清除对应缓存。DessertService中getPage()（前台用户）调用selectPage仅返回上架商品，getPageAdmin()（管理后台）调用selectPageAdmin返回全部商品。')
P('【购物车与订单模块】CartService提供6个核心方法：getUserCart(userId)查询用户购物车列表（连表获取商品名、价格和图片URL）；addToCart(userId,productId,quantity)实现智能去重——先调用selectByUserAndProduct查重，已存在则updateQuantity累加数量，不存在则insert新记录；getCartCount(userId)使用Stream流式计算购物车所有商品数量总和；updateQuantity(id,quantity)修改单项数量；removeItem(id)删除单项；clearCart(userId)清空用户全部购物车。全部写操作标记@Transactional确保事务原子性。')
P('CartController提供7个端点：list（GET，展示购物车列表）、add（POST，表单提交跳转）、addAjax（POST+@ResponseBody，返回JSON——success/message/cartCount，用于详情页无刷新交互）、update（POST，修改数量后重定向）、remove（GET /remove/{id}，删除单项）、clear（GET /clear，清空购物车）、checkout（POST，提交订单）。getCurrentUserId()方法从SecurityContextHolder获取Authentication→提取principal中的username→通过UserService.findByUsername()查询完整User对象→返回userId，保证了用户身份的真实性。')
P('OrderService的createOrder(userId)方法实现购物车到订单的完整转换流程：查询用户购物车→判空→遍历累加每个商品的subtotal（price×quantity）得出总金额→使用DateTimeFormatter生成"ORD"+"yyyyMMddHHmmss"格式时间戳+UUID.randomUUID()前6位大写随机码作为唯一订单号→设置状态为"待付款"→插入t_order表→清空用户购物车。整体在@Transactional事务保护下执行，确保订单创建与购物车清空的原子性。')
P('【管理后台模块】AdminController（映射/admin路径，WebSecurityConfig中限制仅ROLE_admin可访问）提供3个端点。dashboard()方法聚合看板数据：调用DessertService.countAll()获取总商品数，UserMapper.countAll()获取总用户数，OrderMapper.selectAll()获取全部订单列表。近7天订单趋势使用LinkedHashMap存储日期到订单数的映射，遍历全部订单的createTime按LocalDate.toLocalDate()截断日期维度统计，生成trendDays（MM-DD格式标签）和trendValues（订单数量）两个List。orderList()方法获取全部订单列表供管理员查看，每条订单显示订单号、用户名、金额、状态（status-badge标签，根据状态值动态切换status-pending/status-shipped/status-completed样式）和操作列（下拉选择框+更新按钮）。updateStatus()方法接收订单ID和目标状态参数，调用orderMapper.updateStatus()更新t_order表。')

H('4.3 缓存优化（声明式+分布式双层缓存架构）', 2)
P('系统针对不同数据访问特征采用了分层缓存策略。Spring Boot启动类DessertApplication通过@EnableCaching开启声明式缓存支持，同时exclude={RedisAutoConfiguration.class,RedisRepositoriesAutoConfiguration.class}排除Redis自动配置以避免Redis未安装时启动报错。')
P('第一层——声明式缓存（Spring Cache抽象层，适用于高频低频修改的单体查询）。DessertService.getById(id)方法标注@Cacheable(value="product", key="#id")——首次查询执行SQL后结果自动存入product缓存区，后续相同ID的查询直接从缓存返回，完全跳过数据库访问。update(product)方法标注@CachePut(value="product", key="#product.id")——商品更新后将新数据写入缓存，保证缓存与数据库同步。delete(id)和toggleSale(id,onSale)方法标注@CacheEvict(value="product", key="#id")——数据变更或删除后立即清除对应缓存条目，避免脏读。')
P('第二层——分布式缓存（RedisTemplate编程式控制，适用于全局共享的高频列表查询）。CategoryService.getAll()方法实现了完整的"缓存优先"逻辑：①通过isRedisAvailable()尝试ping Redis连接判断可用性；②Redis可用时调用redisTemplate.opsForValue().get("category:all")尝试读取缓存——命中则直接返回（日志输出"✅ Redis缓存命中"），未命中则执行categoryMapper.selectAll()查询MySQL数据库并将结果通过redisTemplate写入Redis（key="category:all"，TTL=30分钟，日志输出"⚠️ 缓存未命中→💾 查询数据库→✅ 已写入Redis缓存"）；③Redis不可用时自动降级为ConcurrentHashMap内存缓存方案——内部CacheEntry类封装了分类数据List和expireTime过期时间戳，通过isExpired()方法判断是否过期，未过期返回内存数据（日志输出"✅ 内存缓存命中"），过期则重新查库并替换内存条目（日志输出"✅ 已写入内存缓存"）。增删改操作（add/update/delete）均调用clearCache()方法同步清除Redis键值和内存缓存条目，日志输出"🔄 数据已变更，缓存已清除"。此设计保证了Redis安装与否系统均可正常运行，实现了优雅降级。')
doc.add_page_break()

# ====================================================================
# 第5章
# ====================================================================
H('第5章 系统测试')
H('5.1 功能测试', 2)
P('系统功能测试覆盖了全部7个功能模块的完整业务场景：')
P('① 用户认证测试——使用admin/123456登录，验证登录成功跳转/index欢迎页，Header显示"🌸 admin"用户名和管理员标识；使用bob/123456登录验证普通用户登录成功；使用错误密码admin/wrongpassword验证页面显示"❌ 用户名或密码错误"提示；点击"🚪退出"验证退出成功并显示"👋 已安全退出"。新用户注册后使用新账号登录验证注册功能正常。')
P('② 角色权限测试——bob用户登录后验证侧边栏仅显示"🏠首页""🍰商品管理""🛒我的购物车"三个菜单，不显示"📂分类管理""📊管理控制台""📦订单管理"；商品列表操作列仅显示"🔍详情"按钮，不显示编辑/上下架/删除；直接访问/category/list路径被拦截跳转到🚫403禁止访问页。admin用户登录后验证全部6个菜单项可见且功能正常，403测试中点击管理后台入口可正常访问。')
P('③ 商品CRUD+上下架测试——admin添加测试商品（名称"测试商品"、"数码电子"分类、99.99元、上传本地JPG图片），验证添加成功后列表页缩略图正常显示（onerror降级机制有效）；点击"🔍详情"验证详情页展示完整信息和大图；点击"✏️编辑"修改价格为88.88元验证修改成功；点击"📴下架"验证状态切换为下架且前台bob用户列表中不再出现该商品；点击"✨上架"验证恢复上架后bob用户重新可见。')
P('④ 多条件搜索+分页测试——搜索关键词"Spring"验证仅返回Spring Boot实战商品；选择"图书教材"分类验证显示该分类下2本图书；设置价格区间50-100元验证仅显示69元和59元两本图书；同时使用keyword="Boot"+categoryId=2+minPrice=50+maxPrice=100验证三条件组合查询返回Spring Boot实战；验证分页控件（5条/页）首页/上一页/下一页/尾页功能，翻页后浏览器URL中keyword/categoryId等参数保留。')
P('⑤ 商品详情页Ajax测试——进入商品详情页，将数量调整为3，点击"🛒加入购物车"，验证按钮变为"⏳添加中..."后变为"✅已添加"，提示信息显示"✨ 已添加到购物车！（购物车共3件）"；未登录状态点击验证提示"请先登录~ ✨"。')
P('⑥ 购物车+订单测试——进入购物车页面验证商品图片缩略图、名称、单价¥69.00、数量3、小计¥207.00均正确；点击+增至4验证小计更新为¥276.00；点击-减至1验证按钮disabled不能减至0以下；点击🗑️移除验证商品从列表消失；添加多个商品后验证底部结算栏"共X种商品"和"合计¥XXX.XX"自动正确计算；点击"✨立即结算"验证生成订单并显示订单号和总金额，购物车被清空为🛒空空如也状态。')
P('⑦ 管理后台测试——进入📊管理控制台验证统计卡片数据正确（总商品数=5初始+新增、总订单数=1、总用户数=2）；ECharts图表正常渲染蜜桃粉到薰衣草紫渐变柱体，X轴显示近7天日期，Y轴自动刻度；若该天无订单则柱高为0。进入📦订单管理验证订单列表中包含刚创建的订单（订单号/用户名/金额/状态/时间），将状态下拉切换为"已发货"后点击"💾更新"验证状态修改成功并显示"✨ 订单状态已更新为：已发货"。')

H('5.2 界面测试', 2)
P('界面测试在Google Chrome 126、Microsoft Edge 126和Mozilla Firefox 128三种主流浏览器上进行。所有页面的毛玻璃效果（backdrop-filter: blur() saturate()）在现代浏览器中完美渲染，CSS Grid和Flexbox弹性布局在不同分辨率下表现一致。配色方面，奶油白主色搭配蜜桃粉和薰衣草紫的点缀在三种浏览器中颜色还原准确，渐变过渡自然。')
P('响应式设计测试中，将浏览器窗口缩小至768px宽度以下（@media断点），验证侧边栏从220px收窄至180px、搜索栏表单自动换行为垂直排列、欢迎页功能卡片由三列变为单列堆叠；缩小至480px以下，验证侧边栏隐藏、页面适配手机端竖屏浏览。登录页浮动emoji泡泡动画在Chrome和Edge中流畅运行（Firefox中动画稍慢但仍正常）。按钮悬停的弹性缩放动画（cubic-bezier回弹）交互体验自然不生硬。商品详情页的图片上传预览（FileReader即时渲染）和Ajax加入购物车（Fetch API）在所有浏览器中功能正常。整体界面配色柔和统一，文字层级清晰，交互反馈即时，无障碍问题。')

doc.add_page_break()

# ====================================================================
# 第6章
# ====================================================================
H('第6章 小结')
P('在本次课程设计中主要完成了以下几个方面的工作：')
P('1）系统学习了Spring Boot 2.7、MyBatis、Spring Security、Thymeleaf、Redis、ECharts等主流JavaEE技术栈的官方文档和最佳实践，深入理解了Spring Boot自动配置原理、MyBatis动态SQL构建机制、Spring Security过滤器链认证流程、Redis缓存策略与数据一致性保障方案等核心技术原理。')
P('2）完成了智慧商品信息管理系统的全部开发工作，严格遵循软件工程"需求分析→环境搭建→数据库设计→后端开发→前端开发→安全集成→缓存优化→功能扩展→UI美化→系统测试"的标准流程。系统最终实现了7张数据库表（t_user/t_role/t_user_role/category/product/t_cart/t_order）、6个实体类、5个Mapper接口及XML映射文件、5个Service服务层、6个Controller控制器（Home/Dessert/Cart/Category/User/Admin）、12个Thymeleaf模板页面、1345行CSS设计令牌体系的功能规模。')
P('3）在技术实现上体现了多项工程化设计思维：(a)MVC三层分层架构实现关注点分离；(b)RBAC基于角色的访问控制模型实现权限隔离；(c)声明式缓存+Redis分布式缓存双层架构配合内存降级方案实现高可用缓存策略；(d)PageHelper物理分页避免全表扫描；(e)MultipartFile+UUID文件上传处理确保文件名唯一性；(f)Fetch API+@ResponseBody实现前后端Ajax异步交互；(g)Thymeleaf sec:authorize标签实现前端动态权限菜单；(h)CSS Design Token体系（:root变量+语义化命名）实现全局样式统一管理。')
P('4）在UI设计上独创了"奶油可爱高级风"设计语言——通过奶油白/蜜桃粉/薰衣草紫/香槟金四色体系和Glassmorphism毛玻璃全局应用，营造出温暖柔和、具有差异化特色的视觉体验，在众多采用默认Bootstrap或深蓝商务风格的课程设计作品中形成了鲜明的辨识度。')
P('5）完成了课程设计报告的撰写，对各阶段的设计思路、技术选型理由、数据库E-R模型、核心代码逻辑和实现细节做了系统性的阐述和总结。')
P('本次设计虽然全面完成了课程要求并在UI美观度、业务完整性和系统扩展性方面做了大量超出要求的额外工作，但仍有可以进一步完善的方向。首先，当前前端基于Thymeleaf服务端渲染+iframe伪单页框架，未来可考虑采用Vue 3+Element Plus前后端分离架构提升页面切换流畅度和组件复用性。其次，商品搜索目前使用MySQL LIKE模糊查询，数据量增大后可引入Elasticsearch全文检索引擎提升搜索性能。再次，购物车当前存储在数据库表中，高并发场景下可迁移至Redis缓存减少数据库写压力。此外，未来还可扩展订单物流追踪、数据导出（Excel/CSV）、操作日志审计（Spring AOP）、图形验证码登录保护等功能。')
P('通过本次课程设计，我深刻体会到了一个完整Web应用从零到一的设计实现全过程。在攻克Spring Security配置不生效、MyBatis字段映射错误、Redis连接超时降级、ECharts CDN被墙导致看板白屏（后改用国内BootCDN异步加载解决）、CSS绝对定位在表格单元格失效导致缩略图不显示（后改用简单img+固定尺寸解决）等一系列技术难题的过程中，我锻炼了独立分析和解决复杂工程问题的能力。本次课程设计不仅巩固了课堂理论知识，更积累了宝贵的全栈项目实战经验，为未来的学习和职业发展奠定了坚实基础。')

# 保存
output_path = r'D:\deepseek\deepseek\dessert-management\课程设计报告-智慧商品信息管理系统-马椿慧.docx'
doc.save(output_path)
print('OK: ' + output_path)
