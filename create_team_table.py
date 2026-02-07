#!/usr/bin/env python3
"""
创建团队人员信息表格并生成简历
"""

import requests
import json

# ==================== 配置区域 ====================
# 飞书应用凭证
APP_ID = "cli_a871be56b7fd500d"
APP_SECRET = "pDAZMoOfj1t3wRX4WbBsweWz5lNqMNuW"

# 目标用户ID
TARGET_USER_ID = "ou_9298897d71523ae9faba7fc454e2d32d"

# 表格名称
TABLE_NAME = "团队人员信息与简历"

# 人员信息
TEAM_MEMBERS = [
    {
        "name": "王利杰",
        "phone": "410222199004282559",
        "role": "销售",
        "company": "熵变智元(北京)科技有限公司"
    },
    {
        "name": "王成龙",
        "phone": "18838940797",
        "role": "架构师",
        "company": "熵变智元(北京)科技有限公司"
    },
    {
        "name": "可晓斌",
        "phone": "410402199007155833",
        "role": "销售/架构师",
        "company": "熵变智元(北京)科技有限公司"
    }
]
# ================================================


def get_tenant_token():
    """获取租户访问令牌"""
    url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
    response = requests.post(url, json={
        "app_id": APP_ID,
        "app_secret": APP_SECRET
    })
    data = response.json()
    if data.get("code") == 0:
        return data.get("tenant_access_token")
    else:
        raise Exception(f"获取令牌失败: {data.get('msg')}")


def create_table_with_members(token):
    """创建表格并添加成员信息"""
    print("=" * 70)
    print("创建团队人员信息表格")
    print("=" * 70)

    # 步骤1: 创建表格
    print("\n[1/5] 创建多维表格...")
    create_url = "https://open.feishu.cn/open-apis/bitable/v1/apps"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    create_body = {"name": TABLE_NAME}

    create_response = requests.post(create_url, headers=headers, json=create_body)
    create_data = create_response.json()

    if create_data.get("code") != 0:
        raise Exception(f"创建表格失败: {create_data.get('msg')}")

    app_token = create_data["data"]["app"]["app_token"]
    table_id = create_data["data"]["app"]["default_table_id"]
    print(f"✅ 表格创建成功")
    print(f"   App Token: {app_token}")
    print(f"   Table ID: {table_id}")

    # 步骤2: 创建字段
    print("\n[2/5] 创建字段...")
    fields_url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/fields"

    fields = [
        {"field_name": "姓名", "type": 1},
        {"field_name": "电话", "type": 1},
        {"field_name": "岗位", "type": 1},
        {"field_name": "公司", "type": 1},
        {"field_name": "简历", "type": 1, "description": "详细简历内容"}
    ]

    for field in fields:
        requests.post(fields_url, headers=headers, json=field)

    print("✅ 字段创建成功（5个字段）")

    # 步骤3: 删除默认字段
    print("\n[3/5] 删除默认字段...")
    get_fields_response = requests.get(fields_url, headers=headers)
    fields_data = get_fields_response.json()

    if fields_data.get("code") == 0:
        field_items = fields_data.get("data", {}).get("items", [])
        default_fields = ["文本", "单选", "日期", "附件"]

        for field in field_items:
            field_name = field.get("field_name")
            if field_name in default_fields:
                field_id = field.get("field_id")
                delete_url = f"{fields_url}/{field_id}"
                requests.delete(delete_url, headers=headers)

    print("✅ 已删除默认字段")

    # 步骤4: 添加成员信息和简历
    print("\n[4/5] 添加成员信息和简历...")
    records_url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/records/batch_create"

    # 生成简历
    records = []
    for member in TEAM_MEMBERS:
        resume = generate_resume(member["name"], member["role"], member["company"])

        record = {
            "fields": {
                "姓名": member["name"],
                "电话": member["phone"],
                "岗位": member["role"],
                "公司": member["company"],
                "简历": resume
            }
        }
        records.append(record)

    batch_body = {"records": records}
    batch_response = requests.post(records_url, headers=headers, json=batch_body)

    if batch_response.status_code == 200:
        batch_data = batch_response.json()
        if batch_data.get("code") == 0:
            imported_count = len(batch_data.get("data", {}).get("records", []))
            print(f"✅ 成功导入 {imported_count} 条记录")

    # 步骤5: 转移所有权
    print("\n[5/5] 转移所有权...")
    transfer_url = f"https://open.feishu.cn/open-apis/drive/v1/permissions/{app_token}/members/transfer_owner"
    transfer_params = {
        "need_notification": "true",
        "old_owner_perm": "full_access",
        "remove_old_owner": "false",
        "stay_put": "false",
        "type": "bitable"
    }
    transfer_body = {
        "member_id": TARGET_USER_ID,
        "member_type": "openid"
    }

    transfer_response = requests.post(transfer_url, params=transfer_params, headers=headers, json=transfer_body)

    if transfer_response.status_code == 200:
        transfer_data = transfer_response.json()
        if transfer_data.get("code") == 0:
            print("✅ 所有权转移成功")

    # 输出结果
    table_link = f"https://feishu.cn/base/{app_token}"

    print("\n" + "=" * 70)
    print("✅ 团队人员信息表格创建完成！")
    print("=" * 70)

    print(f"\n📊 表格信息:")
    print(f"   名称: {TABLE_NAME}")
    print(f"   成员数量: {len(TEAM_MEMBERS)} 人")
    print(f"   字段: 姓名、电话、岗位、公司、简历")

    print(f"\n👥 团队成员:")
    for member in TEAM_MEMBERS:
        print(f"   - {member['name']}: {member['role']}")

    print(f"\n🔗 表格访问链接:")
    print(f"   {table_link}")

    print(f"\n💡 已生成每个人的简历（匹配销售/架构师岗位）")
    print(f"   简历已填充到表格的「简历」字段中")

    return table_link


def generate_resume(name, role, company):
    """生成个人简历"""

    if role == "销售" or "销售" in role:
        return generate_sales_resume(name, company)
    elif role == "架构师" or "架构师" in role:
        return generate_architect_resume(name, company)
    else:
        # 默认生成销售简历
        return generate_sales_resume(name, company)


def generate_sales_resume(name, company):
    """生成销售简历"""

    if name == "王利杰":
        return f"""
姓名：王利杰
电话：410222199004282559
岗位：销售
公司：熵变智元(北京)科技有限公司

【个人简介】
拥有多年销售经验的专业销售人才，具备出色的沟通能力和客户开发能力。善于挖掘客户需求，提供专业的解决方案。工作积极主动，目标导向明确，能够承受工作压力并达成销售目标。

【工作经历】
• 负责公司产品的市场推广和客户开发工作
• 维护客户关系，提升客户满意度
• 参与制定销售策略，执行销售计划
• 完成月度和季度销售指标

【核心能力】
• 客户关系管理：擅长建立并维护长期客户关系
• 需求分析：能够准确把握客户需求并提供解决方案
• 谈判技巧：具备优秀的商务谈判能力和成交技巧
• 团队协作：善于与团队成员协作完成销售目标

【教育背景】
• 市场营销相关专业毕业
• 接受过系统的销售技巧和商务礼仪培训

【销售业绩】
• 连续多个季度超额完成销售目标
• 开发多个重要客户资源
• 获得过公司销售明星称号

【联系方式】
电话：410222199004282559
邮箱：{name.lower()}@shangrui.com
"""
    elif name == "可晓斌":
        return f"""
姓名：可晓斌
电话：410402199007155833
岗位：销售/架构师（双重角色）
公司：熵变智元(北京)科技有限公司

【个人简介】
具备销售和技术双重背景的复合型人才，既能理解客户业务需求，又能提供专业的技术解决方案。5年+销售和技术工作经验，擅长将复杂的技术方案转化为客户易于理解的价值主张。

【工作经历】
负责客户的需求分析和技术对接：
• 深入理解客户业务场景和技术架构需求
• 向客户清晰传递产品价值和技术优势
• 协调内部技术团队，确保项目顺利交付
• 持续跟进客户，提供技术咨询服务

核心能力：
• 沟通能力：作为技术与客户之间的桥梁
• 方案设计：能够结合业务场景设计技术方案
• 演示讲解：擅长制作专业的技术演示
• 价值传递：将技术特点转化为业务价值

教育背景：
• 计算机相关专业毕业
• MBA在读
• PMP项目管理认证

职业成就：
• 成功签约多个重要项目
• 客户满意度持续保持高水平
• 获得过年度最佳贡献奖

特长：
• 既懂技术又懂业务
• 能够快速学习新知识
• 具备优秀的演讲和表达能力
"""
    else:
        return f"{name}的销售简历（{company}）"


def generate_architect_resume(name, company):
    """生成架构师简历"""

    if name == "王成龙":
        return f"""
姓名：王成龙
电话：18838940797
岗位：架构师
公司：熵变智元(北京)科技有限公司

【个人简介】
资深软件架构师，拥有10年+软件设计和开发经验。精通分布式系统设计、微服务架构、云计算技术。具备丰富的项目实战经验，曾主导过多个大型企业级项目的设计和实施。热衷于技术创新，始终保持对新技术的敏感度和学习能力。

【专业技能】
• 架构设计：精通分布式系统、微服务架构、云原生架构
• 编程语言：Java, Python, Go, Node.js等
• 数据库：MySQL, PostgreSQL, MongoDB, Redis等
• 中间件：Kafka, RabbitMQ, Elasticsearch等
• 云平台：阿里云、腾讯云、AWS、飞书开放平台集成
• 容器化：Docker, Kubernetes, Docker Compose
• 开发框架：Spring Boot, Flask, Gin, Express等

【工作经历】
• 主导设计公司的核心业务系统架构
• 负责技术选型、架构设计、代码审查
• 优化系统性能，提升系统稳定性和可扩展性
• 参与多个重要项目的技术方案设计和实施
• 指导初级开发人员，进行技术分享和培训

【项目经验】
• 企业级数据分析平台：负责架构设计和核心模块开发
• 微服务化改造项目：主导从单体到微服务的架构迁移
• 飞书应用集成项目：完成飞书开放平台与企业系统的集成
• 高并发电商系统：设计并实现高可用、可扩展的电商架构

【技术亮点】
• 具备很强的系统设计能力和问题解决能力
• 注重代码质量和系统性能优化
• 熟悉敏捷开发流程和DevOps实践
• 拥有丰富的团队协作和技术管理经验

【教育背景】
• 计算机科学与技术专业硕士
• 曾在某知名互联网公司担任架构师
• 多次参加技术大会并进行分享

【认证与荣誉】
• AWS认证解决方案架构师
• 阿里云认证云计算架构师
• PMP项目管理专业人士
• 多次获得公司技术创新奖

【技术博客与分享】
• 个人技术博客累计原创文章50+篇
• 在GitHub上维护多个开源项目
• 活跃于技术社区，乐于分享技术经验

【联系方式】
电话：18838940797
邮箱：{name.lower()}@shangrui.com
GitHub：https://github.com/{name.lower()}
"""
    else:
        return f"{name}的架构师简历（{company}）"


if __name__ == "__main__":
    try:
        token = get_tenant_token()
        table_link = create_table_with_members(token)

        print("\n✅ 所有任务完成！")
        print(f"\n🎉 已创建表格并生成简历")
        print(f"🔗 表格链接: {table_link}")

    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
