CREATE TABLE books (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(200) NOT NULL,
    author VARCHAR(100) NOT NULL,
    status ENUM('unread', 'reading', 'completed') DEFAULT 'unread',
    rating INT DEFAULT 0,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- 插入测试数据
INSERT INTO books (title, author, status, rating) VALUES 
('Vue.js 设计与实现', '尤雨溪', 'reading', 4),
('Flask Web开发实战', '李辉', 'unread', 0),
('深入理解ES6', 'Nicholas C. Zakas', 'completed', 5),
('Python编程：从入门到实践', 'Eric Matthes', 'reading', 4),
('JavaScript高级程序设计', 'Matt Frisbie', 'completed', 5);

-- 验证
SELECT * FROM books;