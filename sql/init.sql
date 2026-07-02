-- ============================================
-- 智慧商品信息管理系统 - MySQL初始化脚本
-- 数据库: smart_shop_mch
-- ============================================

CREATE DATABASE IF NOT EXISTS smart_shop_mch DEFAULT CHARSET utf8mb4;
USE smart_shop_mch;

DROP TABLE IF EXISTS t_user_role;
DROP TABLE IF EXISTS t_user;
DROP TABLE IF EXISTS t_role;
DROP TABLE IF EXISTS t_cart;
DROP TABLE IF EXISTS t_order;
DROP TABLE IF EXISTS product;
DROP TABLE IF EXISTS category;

CREATE TABLE t_user (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(200) NOT NULL,
    password VARCHAR(200) NOT NULL,
    active   INT(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

CREATE TABLE t_role (
    id   INT AUTO_INCREMENT PRIMARY KEY,
    role VARCHAR(200)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='角色表';

CREATE TABLE t_user_role (
    id      INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    role_id INT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户角色关联表';

CREATE TABLE category (
    id    INT AUTO_INCREMENT PRIMARY KEY,
    name  VARCHAR(100) NOT NULL,
    descp VARCHAR(500)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='商品分类表';

CREATE TABLE product (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    name         VARCHAR(100) NOT NULL,
    photo_url    VARCHAR(500),
    price        DOUBLE,
    descp        VARCHAR(500),
    release_date DATE,
    cat_id       INT,
    is_on_sale   TINYINT(1) DEFAULT 1 COMMENT '1上架 0下架'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='商品详情表';

CREATE TABLE t_cart (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    user_id     INT NOT NULL,
    product_id  INT NOT NULL,
    quantity    INT NOT NULL DEFAULT 1,
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_user_id (user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='购物车表';

CREATE TABLE t_order (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    order_no    VARCHAR(50) NOT NULL UNIQUE,
    user_id     INT NOT NULL,
    total_price DOUBLE NOT NULL,
    status      VARCHAR(20) NOT NULL DEFAULT '待付款',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_order_no (order_no),
    INDEX idx_user_id (user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='订单表';

-- 初始数据
INSERT INTO t_user (username, password, active) VALUES
('admin', '{noop}123456', 1),
('bob',   '{noop}123456', 1);

INSERT INTO t_role (role) VALUES ('ROLE_admin'), ('ROLE_normal');
INSERT INTO t_user_role (user_id, role_id) VALUES (1, 1), (2, 2);

INSERT INTO category (name, descp) VALUES
('数码电子', '手机、电脑等3C数码产品'),
('图书教材', '各类学习与课外阅读书籍'),
('生活居家', '日常居家必备好物');

INSERT INTO product (name, photo_url, price, descp, release_date, cat_id, is_on_sale) VALUES
('高性能轻薄本',       '/img/p1.jpg', 5999.0, '适合办公和学习的轻薄笔记本，续航超长',       '2024-02-15', 1, 1),
('Spring Boot实战',   '/img/p2.jpg', 69.0,   '企业级开发权威指南，快速上手Web应用',          '2024-04-20', 2, 1),
('MyBatis底层原理',    '/img/p3.jpg', 59.0,   '深入理解持久层框架，掌握动态SQL技术',           '2024-05-01', 2, 1),
('纯棉亲肤毛巾',       '/img/p4.jpg', 29.9,   '100%纯棉，柔软亲肤，不掉毛',                   '2024-03-10', 3, 1),
('无线降噪耳机',       '/img/p5.jpg', 499.0,  '深度降噪，沉浸式音质体验',                     '2024-06-01', 1, 1);
