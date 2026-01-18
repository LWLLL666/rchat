
-- 用户表（账号密码登录）
CREATE TABLE user (
    id INT PRIMARY KEY AUTO_INCREMENT COMMENT '用户ID',
    username VARCHAR(50) NOT NULL UNIQUE COMMENT '用户名',
    password VARCHAR(255) NOT NULL COMMENT '登录密码（加密）',
    phone VARCHAR(20) UNIQUE COMMENT '手机号',
    age INT COMMENT '年龄',
    face_encoded BLOB COMMENT '人脸特征向量（用于人脸登录）',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '注册时间'
) COMMENT='用户基础信息表';

