
-- -- 用户表（账号密码登录）
-- CREATE TABLE user (
--     id INT PRIMARY KEY AUTO_INCREMENT COMMENT '用户ID',
--     username VARCHAR(50) NOT NULL UNIQUE COMMENT '用户名',
--     password VARCHAR(255) NOT NULL COMMENT '登录密码（加密）',
--     phone VARCHAR(20) UNIQUE COMMENT '手机号',
--     age INT COMMENT '年龄',
--     face_encoded BLOB COMMENT '人脸特征向量（用于人脸登录）',
--     create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '注册时间'
-- ) COMMENT='用户基础信息表';

-- CREATE TABLE chat_session (
--   id VARCHAR(64) PRIMARY KEY,
--   user_id VARCHAR(64) NOT NULL,
--   title VARCHAR(100) DEFAULT '新会话',

--   model_key VARCHAR(50) DEFAULT 'qwen2.5',
--   temperature FLOAT DEFAULT 0.5,
--   use_knowledge TINYINT DEFAULT 0,

--   create_time DATETIME DEFAULT CURRENT_TIMESTAMP
-- ) COMMENT='聊天会话表';


-- CREATE TABLE chat_message (
--   id INT PRIMARY KEY AUTO_INCREMENT,
--   session_id VARCHAR(64) NOT NULL,
--   role VARCHAR(10) NOT NULL,
--   content TEXT NOT NULL,
--   create_time DATETIME DEFAULT CURRENT_TIMESTAMP
-- ) COMMENT='聊天消息表';


-- 自定义模板
-- ALTER TABLE chat_session
-- ADD COLUMN prompt_template_key VARCHAR(50) DEFAULT 'default' COMMENT 'Prompt模板';
-- CREATE TABLE prompt_template (
--     id INT PRIMARY KEY AUTO_INCREMENT,
--     template_key VARCHAR(50) UNIQUE COMMENT '模板标识',
--     template_name VARCHAR(100) COMMENT '模板名称',
--     system_prompt TEXT COMMENT 'system 提示词',
--     user_prompt TEXT COMMENT '用户提示模板，如 {question}',
--     use_history TINYINT DEFAULT 1 COMMENT '是否启用历史消息',
--     description VARCHAR(255),
--     create_time DATETIME DEFAULT CURRENT_TIMESTAMP
-- ) COMMENT='Prompt 模板表';

-- 测试数据
-- INSERT INTO prompt_template
-- (template_key, template_name, system_prompt, user_prompt, use_history, description, create_time)
-- VALUES
-- (
--   'default',
--   '默认对话',
--   '你是一个通用的 AI 助手，能够用清晰、准确的方式回答用户的问题。',
--   '{question}',
--   1,
--   '不带特定角色设定的通用对话模板',
--   NOW()
-- );
-- INSERT INTO prompt_template
-- (template_key, template_name, system_prompt, user_prompt, use_history, description, create_time)
-- VALUES
-- (
--   'coder',
--   '程序员助手',
--   '你是一名经验丰富的软件工程师，擅长使用清晰的步骤、代码示例和工程化思维来解决问题。回答时尽量给出可运行的示例代码，并解释关键点。',
--   '{question}',
--   1,
--   '面向程序员的技术问答与代码生成模板',
--   NOW()
-- );

-- INSERT INTO prompt_template
-- (template_key, template_name, system_prompt, user_prompt, use_history, description, create_time)
-- VALUES
-- (
--   'writer',
--   '写作助手',
--   '你是一名专业写作助手，擅长将零散想法整理成结构清晰、语言流畅的文字。根据用户需求选择合适的语气和风格进行创作。',
--   '{question}',
--   1,
--   '用于文章、文案、报告等写作场景的模板',
--   NOW()
-- );



-- CREATE TABLE tcm_herb (
--     id INT PRIMARY KEY AUTO_INCREMENT COMMENT '主键',
--     name VARCHAR(50) NOT NULL COMMENT '中药名',
--     alias VARCHAR(100) COMMENT '别名',
--     nature VARCHAR(50) COMMENT '性味（寒热温凉、甘苦辛等）',
--     meridian VARCHAR(100) COMMENT '归经',
--     effects TEXT COMMENT '功效',
--     indications TEXT COMMENT '主治',
--     usage_method TEXT COMMENT '用法用量',
--     contraindications TEXT COMMENT '禁忌',
--     description TEXT COMMENT '补充说明',
--     create_time DATETIME DEFAULT CURRENT_TIMESTAMP,
--     update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
--     UNIQUE KEY uk_name (name)
-- ) COMMENT='中药基础知识库';


INSERT INTO tcm_herb
(name, alias, nature, meridian, effects, indications, usage_method, contraindications, description)
VALUES
(
'人参',
'白参, 红参',
'甘、微苦，微温',
'归脾、肺、心经',
'大补元气，复脉固脱，补脾益肺，生津安神',
'体虚欲脱，肢冷脉微，脾虚食少，肺虚喘咳，津伤口渴',
'煎服 3～9g，另煎兑服',
'实热证、正气不虚者慎用',
'人参为补气要药，不宜与藜芦同用'
);

INSERT INTO tcm_herb
(name, alias, nature, meridian, effects, indications, usage_method, contraindications, description)
VALUES
(
'黄芪',
'北芪',
'甘，微温',
'归脾、肺经',
'补气升阳，固表止汗，利水消肿，生肌',
'气虚乏力，自汗，久泻脱肛，水肿，疮疡难溃',
'煎服 9～30g',
'表实邪盛、阴虚阳亢者慎用',
'常与当归配伍用于补气养血'
);

INSERT INTO tcm_herb
(name, alias, nature, meridian, effects, indications, usage_method, contraindications, description)
VALUES
(
'当归',
'秦归',
'甘、辛，温',
'归肝、心、脾经',
'补血活血，调经止痛，润肠通便',
'血虚萎黄，月经不调，痛经，便秘',
'煎服 6～12g',
'湿盛中满、泄泻者慎用',
'妇科常用要药'
);

INSERT INTO tcm_herb
(name, alias, nature, meridian, effects, indications, usage_method, contraindications, description)
VALUES
(
'甘草',
'国老',
'甘，平',
'归心、肺、脾、胃经',
'补脾益气，清热解毒，祛痰止咳，调和诸药',
'脾虚乏力，咳嗽痰多，咽喉肿痛',
'煎服 3～10g',
'不宜长期大量服用',
'有“十方九草”之称'
);

INSERT INTO tcm_herb
(name, alias, nature, meridian, effects, indications, usage_method, contraindications, description)
VALUES
(
'金银花',
'忍冬花',
'甘，寒',
'归肺、心、胃经',
'清热解毒，疏散风热',
'温病发热，痈肿疔疮，咽喉肿痛',
'煎服 9～15g',
'脾胃虚寒者慎用',
'清热解毒常用药'
);






