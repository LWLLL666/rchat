
-- -- 用户表（账号密码登录）
CREATE TABLE user (
    id INT PRIMARY KEY AUTO_INCREMENT COMMENT '用户ID',
    username VARCHAR(50) NOT NULL UNIQUE COMMENT '用户名',
    password VARCHAR(255) NOT NULL COMMENT '登录密码（加密）',
    phone VARCHAR(20) UNIQUE COMMENT '手机号',
    age INT COMMENT '年龄',
    face_encoded BLOB COMMENT '人脸特征向量（用于人脸登录）',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '注册时间'
) COMMENT='用户基础信息表';

CREATE TABLE chat_session (
  id VARCHAR(64) PRIMARY KEY,
  user_id VARCHAR(64) NOT NULL,
  title VARCHAR(100) DEFAULT '新会话',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) COMMENT='聊天会话表';


CREATE TABLE chat_message (
  id INT PRIMARY KEY AUTO_INCREMENT,
  session_id VARCHAR(64) NOT NULL,
  role VARCHAR(10) NOT NULL,
  content TEXT NOT NULL,
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) COMMENT='聊天消息表';


CREATE TABLE tcm_herb (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) COMMENT '药材名称',
    category VARCHAR(50) COMMENT '分类',
    effect TEXT COMMENT '功效',
    usage TEXT COMMENT '用法',
    taboo TEXT COMMENT '禁忌'
);





