# 飞书表格操作技能总结

> 快速增删改查飞书多维表格，支持wiki嵌入表格的完整操作方案

---

## 🎯 核心功能

### 1. 快速读取表格数据
```python
# 读取表格所有数据
data = read_sheet_data(token, spreadsheet_token, sheet_id)
# 返回: 二维数组 [[行1], [行2], ...]
```

### 2. 智能写入数据
```python
# 写入数据到指定位置
result = write_data_to_sheet(token, spreadsheet_token, sheet_id, start_row, data_rows)
# 支持批量写入，自动处理字段映射
```

### 3. 清除表格内容
```python
# 清除数据（保留表头）
clear_sheet_data(token, spreadsheet_token, sheet_id)
```

### 4. 自动字段映射
根据表格字段自动填充数据，无需手动匹配列位置

---

## 🔑 关键配置参数

### 必需参数
```python
APP_ID = "cli_a871be56b7fd500d"          # 飞书应用ID
APP_SECRET = "pDAZMoOfj1t3wRX4WbBsweWz5lNqMNuW"  # 飞书应用密钥
SPREADSHEET_TOKEN = "AMbfsp0eVhgTgptSjLecWzPynDb"  # 表格Token
SHEET_ID = "0uvGlM"  # 工作表ID（从浏览器URL获取）
```

### 获取Token的方法
1. **从Wiki获取obj_token：**
```bash
GET /open-apis/wiki/v2/spaces/get_node?obj_type=wiki&token={wiki_token}
```

2. **从浏览器URL获取sheet_id：**
```
https://域名.feishu.cn/wiki/{wiki_token}?sheet={sheet_id}
                                      ↑                    ↑
                              wiki_token            sheet_id (从这里获取)
```

---

## 📋 完整功能列表

### ✅ 数据操作
- [x] 读取表格数据（支持指定范围）
- [x] 写入单行数据
- [x] 批量写入数据
- [x] 清除数据（保留表头）
- [x] 更新指定单元格
- [x] 追加数据到末尾

### ✅ 字段处理
- [x] 自动识别表头
- [x] 字段顺序映射
- [x] 空字段自动填充
- [x] 保留原有字段名
- [x] 支持下拉选项字段

### ✅ 数据验证
- [x] 写入结果验证
- [x] 数据完整性检查
- [x] 错误提示和处理

---

## 🛠️ API端点总结

### 认证API
```
POST /open-apis/auth/v3/tenant_access_token/internal
```

### Wiki信息获取
```
GET /open-apis/wiki/v2/spaces/get_node?obj_type=wiki&token={wiki_token}
```

### 读取数据
```
GET /open-apis/sheets/v2/spreadsheets/{spreadsheet_token}/values/{sheet_id}!A1:Z1000
```

### 写入数据
```
PUT /open-apis/sheets/v2/spreadsheets/{spreadsheet_token}/values
Body: {
  "valueRange": {
    "range": "{sheet_id}!A1:Z10",
    "values": [[row1], [row2], ...]
  }
}
```

### 清除数据
```
PUT /open-apis/sheets/v2/spreadsheets/{spreadsheet_token}/values
Body: {
  "valueRange": {
    "range": "{sheet_id}!A2:Z1000",
    "values": [[]]
  }
}
```

---

## 💡 使用场景

### 场景1：批量导入数据
```python
# 准备数据
members = [
    {"name": "张三", "role": "销售", "phone": "13800138000"},
    {"name": "李四", "role": "技术", "phone": "13900139000"}
]

# 字段映射
fields = ["姓名", "岗位", "电话"]

# 写入表格
rows = [[m["name"], m["role"], m["phone"]] for m in members]
write_data_to_sheet(token, spreadsheet_token, sheet_id, 2, rows)
```

### 场景2：追加数据
```python
# 读取现有数据
existing = read_sheet_data(token, spreadsheet_token, sheet_id)

# 追加新数据到末尾
new_row = len(existing) + 1
write_data_to_sheet(token, spreadsheet_token, sheet_id, new_row, [["新数据"]])
```

### 场景3：更新指定行
```python
# 更新第3行数据
write_data_to_sheet(token, spreadsheet_token, sheet_id, 3, [["更新的数据"]])
```

### 场景4：清空表格
```python
# 清除所有数据（保留表头）
clear_sheet_data(token, spreadsheet_token, sheet_id)
```

---

## ⚙️ 核心函数说明

### get_tenant_token()
获取飞书API访问令牌
```python
token = get_tenant_token()
# 返回: tenant_access_token字符串
```

### read_sheet_data(token, spreadsheet_token, sheet_id)
读取表格数据
```python
data = read_sheet_data(token, spreadsheet_token, sheet_id)
# 返回: [[第1行], [第2行], ...]
```

### write_data_to_sheet(token, spreadsheet_token, sheet_id, start_row, data_rows)
写入数据到表格
```python
result = write_data_to_sheet(token, spreadsheet_token, sheet_id, 2, [
    ["数据1", "数据2", "数据3"],
    ["数据4", "数据5", "数据6"]
])
# 返回: {"updatedRows": 2, "updatedColumns": 3, ...}
```

### clear_sheet_data(token, spreadsheet_token, sheet_id)
清除表格数据（保留表头）
```python
result = clear_sheet_data(token, spreadsheet_token, sheet_id)
# 返回: 清除结果信息
```

---

## 📝 实战案例

### 案例1：VC专职人员报备表
```python
# 字段映射
FIELD_ORDER = [
    "序号", "VC合作伙伴名称", "填写人姓名", "填写人角色",
    "VC专职人员姓名", "VC人员岗位角色", "人员类型",
    "业务范围", "简历文件名", "提交日期"
]

# 准备数据
members = [
    {
        "name": "王利杰",
        "role": "面销",
        "type": "在职人员（3个月以上）",
        "resume": "王利杰_简历.docx"
    }
]

# 生成数据行
rows = [[str(i+1), "熵变智元(北京)科技有限公司", "可晓斌",
         "伙伴操盘手", m["name"], m["role"], m["type"],
         "火山+其他业务", m["resume"], "2026-01-13"]
        for i, m in enumerate(members)]

# 写入表格（包含表头）
all_rows = [FIELD_ORDER] + rows
write_data_to_sheet(token, spreadsheet_token, sheet_id, 1, all_rows)
```

---

## ⚠️ 注意事项

### 1. Sheet ID获取
- 从浏览器URL的`?sheet=`参数获取
- 格式类似：`0uvGlM`
- 不是spreadsheet_token！

### 2. 数据格式
- 所有数据必须是二维数组
- 即使是单行也要用`[["数据"]]`格式
- 数组长度要保持一致

### 3. 范围格式
- 使用A1表示法：`{sheet_id}!A1:Z100`
- Sheet ID必须包含在范围中
- 字母列不区分大小写

### 4. API限制
- 需要正确的应用权限
- Tenant token有效期2小时
- 单次写入数据量建议不超过1000行

### 5. 错误处理
常见错误码：
- `90215`: sheet_id不存在或格式错误
- `99991663`: 没有权限访问
- `0`: 成功

---

## 🚀 快速开始

### 安装依赖
```bash
pip install requests
```

### 配置参数
```python
APP_ID = "your_app_id"
APP_SECRET = "your_app_secret"
SPREADSHEET_TOKEN = "from_url_or_api"
SHEET_ID = "from_browser_url"
```

### 执行操作
```python
# 读取
data = read_sheet_data(token, SPREADSHEET_TOKEN, SHEET_ID)

# 写入
write_data_to_sheet(token, SPREADSHEET_TOKEN, SHEET_ID, 2, [
    ["数据1", "数据2", "数据3"]
])
```

---

## 📦 相关文件

### 核心脚本
- `update_feishu_sheet_correct.py` - 完整的表格操作脚本
- `generate_resumes.py` - 简历生成脚本

### 配置文件
- `wiki_sheet_info.json` - Wiki表格信息
- `team_members_info.csv` - 团队成员信息

### 文档
- `飞书表格更新指南.md` - 操作指南
- `README.md` - 项目说明

---

## 🎯 适用场景

✅ 批量导入人员信息
✅ 定期数据报表更新
✅ 自动化数据同步
✅ 表格数据备份
✅ 批量数据修改
✅ 数据统计分析

---

## 🔗 相关链接

- 飞书开放平台: https://open.feishu.cn/
- Sheets API文档: https://open.feishu.cn/document/server-docs/docs/sheets-v3/
- Wiki API文档: https://open.feishu.cn/document/server-docs/docs/wiki-v2/

---

**创建时间**: 2026-01-13
**版本**: v1.0
**作者**: Claude Code
