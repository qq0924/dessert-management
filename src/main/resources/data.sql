-- ============================================
-- 智慧商品信息管理系统 - H2初始化脚本
-- ============================================

CREATE TABLE IF NOT EXISTS t_user (
    id       INT AUTO_INCREMENT PRIMARY KEY, username VARCHAR(200) NOT NULL,
    password VARCHAR(200) NOT NULL, active   INT DEFAULT 1
);
CREATE TABLE IF NOT EXISTS t_role (
    id   INT AUTO_INCREMENT PRIMARY KEY, role VARCHAR(200)
);
CREATE TABLE IF NOT EXISTS t_user_role (
    id INT AUTO_INCREMENT PRIMARY KEY, user_id INT, role_id INT
);
CREATE TABLE IF NOT EXISTS category (
    id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL, descp VARCHAR(500)
);
CREATE TABLE IF NOT EXISTS product (
    id           INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL,
    photo_url    VARCHAR(500), price DOUBLE, descp VARCHAR(500),
    release_date DATE, cat_id INT, is_on_sale INT DEFAULT 1
);
CREATE TABLE IF NOT EXISTS t_cart (
    id INT AUTO_INCREMENT PRIMARY KEY, user_id INT NOT NULL,
    product_id INT NOT NULL, quantity INT NOT NULL DEFAULT 1,
    create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS t_order (
    id INT AUTO_INCREMENT PRIMARY KEY, order_no VARCHAR(50) NOT NULL,
    user_id INT NOT NULL, total_price DOUBLE NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT '待付款',
    create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 初始数据
MERGE INTO t_user (id, username, password, active) VALUES (1, 'admin', '{noop}123456', 1);
MERGE INTO t_user (id, username, password, active) VALUES (2, 'bob', '{noop}123456', 1);
MERGE INTO t_role (id, role) VALUES (1, 'ROLE_admin');
MERGE INTO t_role (id, role) VALUES (2, 'ROLE_normal');
MERGE INTO t_user_role (id, user_id, role_id) VALUES (1, 1, 1);
MERGE INTO t_user_role (id, user_id, role_id) VALUES (2, 2, 2);
MERGE INTO category (id, name, descp) VALUES (1, '数码电子', '手机、电脑等3C数码产品');
MERGE INTO category (id, name, descp) VALUES (2, '图书教材', '各类学习与课外阅读书籍');
MERGE INTO category (id, name, descp) VALUES (3, '生活居家', '日常居家必备好物');

INSERT INTO product (name, photo_url, price, descp, release_date, cat_id, is_on_sale) VALUES
('高性能轻薄本', '/img/p1.jpg', 5999.0, '适合办公和学习的轻薄笔记本，续航超长', '2024-02-15', 1, 1),
('Spring Boot实战', '/img/p2.jpg', 69.0, '企业级开发权威指南，快速上手Web应用', '2024-04-20', 2, 1),
('MyBatis底层原理', '/img/p3.jpg', 59.0, '深入理解持久层框架，掌握动态SQL技术', '2024-05-01', 2, 1),
('纯棉亲肤毛巾', '/img/p4.jpg', 29.9, '100%纯棉，柔软亲肤，不掉毛', '2024-03-10', 3, 1),
('无线降噪耳机', '/img/p5.jpg', 499.0, '深度降噪，沉浸式音质体验', '2024-06-01', 1, 1);

ALTER TABLE t_user ALTER COLUMN id RESTART WITH 3;
ALTER TABLE t_role ALTER COLUMN id RESTART WITH 3;
ALTER TABLE t_user_role ALTER COLUMN id RESTART WITH 3;
ALTER TABLE category ALTER COLUMN id RESTART WITH 4;
ALTER TABLE product ALTER COLUMN id RESTART WITH 6;
ALTER TABLE t_cart ALTER COLUMN id RESTART WITH 1;
ALTER TABLE t_order ALTER COLUMN id RESTART WITH 1;
